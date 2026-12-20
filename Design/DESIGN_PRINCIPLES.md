# Academic Website design principles

1. This website is the professional front door for students, collaborators and visitors. Education, Research and Games are the three dashboard categories; biography and publications remain accessible outside them.
2. Use an academic, astronomy-inspired identity: readable navy, white and gold, supported by distinct category colors; use actual scientific and professional imagery where available.
3. Display only curated public repositories belonging to saturnaxis. Avoid collecting unrelated forks or exposing private projects. Verify public accessibility when adding entries.
4. Direct launch links should require one click. Details use accessible modal dialogs with clear labels, Escape dismissal and links to source/release information. Never invent version information.
5. Support desktop, tablet and mobile without horizontal scrolling; preserve readable text and visible keyboard focus. Use semantic HTML and native controls.
6. Keep the site static, maintainable and deployment-independent. No backend or third-party JavaScript is required for the prototype. Use relative internal paths.
7. Do not publish professional email addresses, credentials or private CV data. Contact delivery requires a separately configured external form endpoint. Collect only required contact information; never send contact fields to analytics.
8. Optional GA4 opt-in only with explicit privacy preferences. No trackers load when configuration is empty or consent is absent. Confirm analytics settings and privacy disclosures before launch.
9. Preserve existing production URLs and keep GitHub project websites independent. Use an independent Pages project repository and add the custom domain only when migration is approved.
10. Version each release; maintain CHANGELOG, README and Design documentation. Use manageable subreleases and ask before any agentic handoff. Full source ZIP at the prototype baseline; later updates can be changed-files ZIPs unless a milestone calls for full source.
11. Public repository; no private email, secrets, or unpublished personal information in any commit. Review assets and documents before committing.
12. Category tiles navigate to dedicated pages; project titles and Details open modal summaries; external launches open new tabs. Shared navigation and contact on every page.
13. X.Y.ZZ versioning; accepted X.Y.00 milestones create GitHub releases. Pushes verify only; deploy accepted releases or explicitly approved previews. Development pages use noindex, follow until launch.
