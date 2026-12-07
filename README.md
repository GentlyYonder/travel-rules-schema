# Gently Yonder Travel Rules Schema

An open JSON format for the travel rules a visitor must know: taxes and levies, entry conditions, customs
allowances, driving, pets, long-stay visas and short-term rental rules. Each rule is one plain sentence tied to
the official page it rests on, with a verbatim quote from that page and the date it was last checked.

- Specification: https://gentlyyonder.com/schema/travel-rules/v1/
- JSON Schema (draft 2020-12): [`v1/schema.json`](v1/schema.json)
- Example rules file: [`v1/examples/rules-file.json`](v1/examples/rules-file.json)
- Validator: `pip install jsonschema && python tools/validate.py your-rules.json`
- Live data in this format: the Gently Yonder Travel Rules Ledger,
  https://gentlyyonder.com/data/travel-rules-v1.json (all rules) and
  https://gentlyyonder.com/data/travel-rules-v1-jp.json (Japan)

## Versions

- 1.1.0 (7 December 2026): optional `jurisdiction.locality` (the city, ward, town or prefecture that sets the rule)
  and `jurisdiction.within` (the larger localities it sits in, nearest first). Files valid under 1.0 stay valid.
- 1.0.0 (7 December 2026): first release.

The Gently Yonder Japan Rules API serves one rules file per place in Japan in this format:
https://gentlyyonder.com/api/v1/jp/index.json

## Principles

1. A rule rests on an official source: a government, a public authority or the operator of the service.
2. The statement says what the source says, no more. No advice, no guarantees.
3. Every main source carries a short evidence quote copied verbatim from the page.
4. Every rule carries the date it was checked; a rule not rechecked in time is unconfirmed.

## Publishing your rules

Local authorities, tourism boards and travel sites can publish their rules in this format as a JSON file
validated against `v1/schema.json`. Open an issue here with the URL and it will be read into the Gently Yonder
Travel Rules Ledger with a link back.

## Licence

The schema, examples and tools are released under CC BY 4.0. Credit "Gently Yonder Travel Rules Schema"
with a link to https://gentlyyonder.com/schema/travel-rules/v1/.
