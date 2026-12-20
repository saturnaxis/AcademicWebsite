# Instant-first development workflow

## Scope and approval
- Default to Instant. Divide each release into at least four small, independently verifiable subreleases; subdivide further when needed.
- Implement only the requested subrelease. If additional capabilities are needed, ask for explicit permission before initiating any agentic handoff. Do not interpret approval of a release as approval of a handoff.
- Preserve prior changes and verify the baseline before editing. Record blockers and unverified checks; never report them as passed.

## Versioning and delivery
- Use X.Y.ZZ for consolidated releases and X.Y.ZZ.NN for in-progress subreleases. VERSION records the actual current source state, including the subrelease suffix until consolidation.
- Keep CHANGELOG.md concise: reverse chronological parent releases with descriptive titles and three to six short bullets when complete. Mark unfinished parent releases as in development; consolidate subrelease changes there. Record detailed subrelease history in the development narrative and tests in verification. Use the completed changelog entry for release notes. Keep README user-facing.
- Deliver changed-files ZIPs for incremental work, with paths relative to the repository root and explicit baseline/overlay instructions. Do not package generated build output, caches or secrets.
- At consolidation, verify the complete release, remove the subrelease suffix, and provide the cumulative changed-files ZIP relative to the preceding consolidated release.
- At accepted X.Y.00 milestones, audit the repository, obtain owner acceptance, and provide full source and changed-files ZIPs. The release workflow must reject subrelease versions and only publish the accepted matching milestone.
- Every successful main-branch push deploys the development preview; official tags and releases require explicit milestone approval. Never change production DNS without approval.

## Verification gates
Run the static build, Python regression tests and JavaScript syntax check for each subrelease. Add focused checks for the changed scope. Visual or interaction changes require browser checks on desktop, tablet and mobile before acceptance. Record unavailable checks as pending. Review privacy, asset rights, public repository status and legacy routes at milestones.
