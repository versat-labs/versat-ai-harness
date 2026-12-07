# Publication preflight

On 2026-12-07 the upstream main was `6247a7c0219f342cdb97cb7815798e053c0a2596`. The authenticated GitHub account had ADMIN repository permission. The paginated releases endpoint returned v0.5.0 and v0.4.0, both published. The exact v0.6.0 release lookup returned HTTP 404. The remote refs contained no v0.6.0 tag.

| Existing tag | Object ID | Commit |
| --- | --- | --- |
| v0.2.0 | bcf6e245d9fe0a2dca4b3b005abe25e42ce07e3b | 85194bf7fb6c708de6a0f29acabb90eaaa1d055f |
| v0.3.0 | db04b4aa645e6bef94b60cd172dcaa4183646a1e | ac69894d94461f7e891dc817bd9ec81498978d0a |
| v0.4.0 | c191f3b126c659fbabfd4ed3d40b474407cfd26a | c191f3b126c659fbabfd4ed3d40b474407cfd26a |
| v0.5.0 | 3805c6de7287b4ef8437edc66e8949a14d798e7a | 464ee911e6bf76551f4739a0815b5742c8778700 |

## Collision rehearsal and review

A disposable bare Git repository held an annotated v0.6.0 tag on the first fixture commit. With the second fixture commit selected for release, the exact tag lookup found the collision and the rehearsal stopped. Compared the remote tag listings before and after. The tag object `ade53eb5dc281d40cb05f697b8bca45a77dfd49d` and its peeled commit `8fa22c3232dae4b48cf84bfdbc812fa79b21360f` were identical in both listings.

Reviewed two additional decision paths against the approved design. An existing release with different notes requires reconciliation before any write. An inaccessible release endpoint leaves the state unknown and requires a successful authenticated read before proceeding. Both were procedural walkthroughs.

## Outstanding observations

Tag creation, the release URL and the comparison against the merged changelog require the protected merge. Codex workspace refresh and native Claude installation of this candidate are unverified.
