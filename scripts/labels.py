"""Labels that readers do not see and search engines read: who the site is about, and its papers.

They follow the schema.org vocabulary, in the JSON-LD form that search engines recommend.
Everything in them already stands on the page they belong to, and there is no email address in them.
"""
import re
from scripts.addresses import SITE_NAME, page_address

OWNER = re.compile(r'(?:B\.|Billy(?: L\.)?) Quarles')
KINDS = {'article': 'ScholarlyArticle', 'note': 'ScholarlyArticle', 'preprint': 'ScholarlyArticle', 'chapter': 'Chapter', 'book': 'Book'}


def filled(**fields):
    return {key: value for key, value in fields.items() if value not in (None, '', [])}


def person(profile, career, site):
    current = [p for p in career['positions'] if p['kind'] == 'faculty' and p['end'] is None]
    profiles = {**profile['scholarly'], **profile['social']}
    return {'@type': 'Person', '@id': site['address'] + '#person'} | filled(
        name=profile['name'], honorificSuffix='PhD', url=site['address'],
        image=site['address'] + 'assets/images/portrait.jpg',
        jobTitle=current[0]['title'] if current else None,
        worksFor=[{'@type': 'CollegeOrUniversity', 'name': p['organization']} for p in current],
        alumniOf=[{'@type': 'CollegeOrUniversity', 'name': e['institution']} for e in career['education']],
        knowsAbout=career['interests'],
        identifier={'@type': 'PropertyValue', 'propertyID': 'ORCID', 'value': profiles['orcid'].rsplit('/', 1)[1]} if profiles['orcid'] else None,
        sameAs=[address for address in profiles.values() if address])


def author(name, owner):
    """Papers list some authors as "Last, First" or "Last, First, Jr.". The site owner points to the one full description."""
    last, *rest = name.split(', ')
    name = ' '.join((*rest[:1], last, *rest[1:]))
    return {'@type': 'Person', '@id': owner['@id'], 'name': owner['name']} if OWNER.fullmatch(name) else {'@type': 'Person', 'name': name}


def paper(row, owner):
    """One row of all_papers, or the book."""
    found_in = {}
    if row['kind'] in ('article', 'note'):
        journal = {'@type': 'Periodical', 'name': row['venue']}
        found_in['isPartOf'] = {'@type': 'PublicationVolume', 'volumeNumber': str(row['volume']), 'isPartOf': journal} if row.get('volume') else journal
    elif row['kind'] == 'chapter': found_in['isPartOf'] = {'@type': 'Book', 'name': row['venue']}
    elif row['kind'] == 'book': found_in['publisher'] = {'@type': 'Organization', 'name': row['venue']}
    else: found_in['creativeWorkStatus'] = 'Preprint'
    addresses = [base + row[key] for key, base in (('doi', 'https://doi.org/'), ('arxiv', 'https://arxiv.org/abs/')) if row.get(key)]
    return {'@type': KINDS[row['kind']]} | filled(
        name=row['title'], author=[author(name, owner) for name in row['authors']],
        datePublished=f"{row['year']}-{row['month']:02}" if row.get('month') else str(row['year']),
        pageStart=str(row['page']) if row.get('page') else None,
        url=addresses[0] if addresses else None, sameAs=addresses[1:], **found_in)


def page_labels(page, site, profile, career, papers=(), topic=None):
    """The labels of one page, or None. Home describes the site, About the person, Publications the papers
    and a research topic its subject. Search engines ask that labels only name what readers can see too."""
    owner = person(profile, career, site)
    if page == 'home':
        graph = [{'@type': 'WebSite', '@id': site['address'] + '#website', 'url': site['address'], 'name': SITE_NAME,
                  'inLanguage': 'en', 'about': {'@id': owner['@id']}}, owner]
    elif page == 'about':
        graph = [{'@type': 'ProfilePage', 'url': page_address(page, site), 'mainEntity': owner}]
    elif page == 'publications':
        graph = [{'@type': 'CollectionPage', 'url': page_address(page, site), 'about': {'@id': owner['@id']},
                  'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(papers), 'itemListElement': [
                      {'@type': 'ListItem', 'position': i, 'item': paper(row, owner)} for i, row in enumerate(papers, 1)]}}]
    elif topic:
        graph = [{'@type': 'CollectionPage', 'url': page_address(page, site)} | filled(
            name=topic['title'], description=topic['overview'], keywords=topic.get('keywords'), inLanguage='en',
            author={'@type': 'Person', '@id': owner['@id'], 'name': owner['name'], 'url': owner['url']})]
    else: return None
    return {'@context': 'https://schema.org', '@graph': graph}
