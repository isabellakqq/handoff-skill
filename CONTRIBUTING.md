# Contributing

Thanks for your interest in contributing to `handoff-skill`.

## How to contribute

1. Open an issue describing the problem or proposal.
2. Fork and create a branch: `feat/<short-name>` or `fix/<short-name>`.
3. Keep changes small and focused.
4. Add or update examples/tests when relevant.
5. Open a PR with:
   - Context
   - What changed
   - How to test
   - Any limitations

## Development guidelines

- Prefer readable Python over clever code.
- Avoid vendor lock-in in core logic.
- Keep prompts/rules auditable.
- Do not claim unsupported capabilities.

## Commit style (recommended)

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation only
- `chore:` maintenance

## Local check

```bash
python3 demo_ingest.py --input sample_handoff.txt --output output/ONBOARDING_SKILL.md
```

If the command runs and output is readable, it's good for V1.
