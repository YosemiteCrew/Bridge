# Publication review

**HOLD until verified.** This gate follows sanitized roadmap, documentation and planning-only CI setup. It is independent of product parity. The review itself confers no authority to change visibility.

- [ ] Verify exact repository owner, repository ID, current visibility, authorized writer, default branch, protections, collaborators with publishing power and expected scope. Stop on a mismatch.
- [ ] Inventory every branch, tag, ref, reachable commit, author metadata, message, historical blob, LFS object and submodule. Check hidden files, deleted content, forks, linked repositories and prior material that could surface.
- [ ] Inspect the exact proposed and resulting tree and diff. Review text, links, filenames, comments, examples, contact data, embedded metadata, binaries and attachments. Use approved secret and personal-data checks and independent human review.
- [ ] Review every open and closed issue, body, comment, edit history where available, attachment, linked pull request, review, discussion, wiki, project and release. Remove private references through an authorized remediation process and repeat review.
- [ ] Review all active and staged workflows, historical runs, logs, caches, artifacts, packages, pages, deployments, webhooks, installed apps, environment scope, approval rules and effective fork permissions. Do not inspect credential values. Assess the effect of public visibility on each surface.
- [ ] Review repository description, topics, homepage, social preview, badges, community files and license choice. Verify rights, notices, third-party links and any source offers with the owner.
- [ ] Record exact reviewed head and ref inventory digest, issue and comment counts, workflow and setting inventories, reviewer roles, UTC timestamp, unresolved surfaces and evidence digest. Verify no concurrent changes immediately before the separate decision.
- [ ] Any inaccessible surface, new content, missing approval, false positive awaiting resolution or unexpected change keeps the repository private. Reinspect after remediation.
- [ ] After a separately authorized visibility action, verify public readback of the exact owner, repository, head, scope, issue links and the reviewed CI state. Verify that the [branch checks](CI.md#branch-policy) match their reviewed definitions and all six product templates remain inactive. Escalate any discrepancy immediately.

No checklist item is completed by publishing this document. See [rights](LICENSING.md) and [security](SECURITY-PRIVACY.md).

## Visibility transition

[GitHub documents](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility#changing-from-private-to-public) that Actions history and logs become public, including paths to shared workflows. Review failed, canceled, aborted, superseded and successful runs and all retained artifacts. Keep workflow definitions under Bridge ownership. Inventory effective push rulesets separately from branch protections. Push rulesets are disabled by this conversion. Require an approved continuity plan and verify effective controls immediately afterward. Do not assume every branch protection disappears. No signing credential is required to stage these documents and inactive workflows.
