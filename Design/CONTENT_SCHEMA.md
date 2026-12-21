# Structured academic content

Five JSON arrays in data/ are validated on every build by scripts/content.py. Production arrays start empty; test fixtures are isolated in tests/test_content.py. IDs are lowercase hyphenated stable identifiers, unique within each collection. Unknown fields and dangling references fail validation.

- research: id, title, overview.
- publications: id, title, authors (array), year (integer), type, themes (research IDs), summary (about, importance, relevance), result, figure (null or path, alt, caption, credit), links (optional publication/software/audio/video HTTPS URLs), projects (existing project IDs).
- courses: id, title, institution, resources (resource IDs).
- resources: id, project (existing education project ID), group.
- highlights: id, kind (publications/resources/projects), target (ID in the selected collection).

The postcard renderer accepts a validated publication and relative asset prefix; compact mode omits the main result. Use unique article IDs within each page and place cards beneath an h2. Figures are local, credited and require meaningful alt text. Media links do not embed remote players. Before publication verify scientific claims, figure permissions, transcripts/captions for media, and external destinations. Bibliographic metadata extensions and synchronization belong to later milestones. No live postcard route or homepage feed is added in this subrelease.

## Public CV privacy
Never copy the private source CV into public assets or Git history. Prepare a separate reviewed PDF and HTML summary, removing personal contact details, private addresses, sensitive student information, hidden metadata and annotations. Verify the redacted PDF text and metadata and obtain explicit approval before adding it to the public repository. Use the shared contact dialog instead of publishing an email address. Review student names and media permissions independently.


Optional course resource_roles maps every referenced resource ID to primary, related, companion, computation or game. When present, coverage must be complete; legacy records without roles render as related. Game roles must match game projects; historical institutions cannot claim primary adoption without a future evidence-backed schema revision.
