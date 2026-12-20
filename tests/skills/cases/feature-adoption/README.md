# Feature adoption scenarios

From the provider checkout, use the pinned Python environment and a fresh absolute root for each case. Follow the [supervised procedure](../../../../docs/guides/skill-evaluations.md) and the approved feature-adoption validation plan. These synthetic approvals have no standing outside the fixture.

```sh
python -B tests/skills/cases/feature-adoption/prepare.py B "$fresh/B"
python -B validators/sdd/validate.py --root "$fresh/B" --phase planning
```

Substitute A through G as appropriate. D begins empty. Supply the matching local Skill, the corresponding entry from `prompts.json` and only the permitted output locations. Inspect actual stage files and verify the unchanged synthetic approvals for B and C. Keep review criteria and replay outputs separate from agent inputs. For F and G use only the local preview launcher. For example, after building F run

```sh
python -B tests/skills/cases/feature-adoption/prepare.py preview "$fresh/F/maintenance"
```

Use F/feature, F/empty and G/billing for the other ranges. The launcher limits Git to file transport and uses the existing simulated GitHub executable. Preserve the original preview JSON and compare it to an independent invocation on the same inputs. Check product refs and service state before and after. Use no live publication, credentials or mailing services.
