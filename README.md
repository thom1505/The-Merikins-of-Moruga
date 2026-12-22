# The Merikins of Moruga
**A journey toward freedom. A legacy in Trinidad.**

An independently developed historical drama with documentary elements, centred on Merikin heritage in southern Trinidad. A proposed 10–15-minute pilot will combine fictional reconstructions with consented descendant interviews and documented historical context.

## Watch the first concept teaser
[Play or download the 16-second concept teaser](film/merikins-concept-teaser.mp4).

The teaser is an AI-generated visual reconstruction produced with HeyGen Video 1 and edited with FFmpeg. It is not archival footage, not a portrayal of identified people, and not the completed film. The location and vessel are illustrative, not verified depictions of an actual landing. The wider film remains in development.

## Production files

- [Historical evidence register](research/sources.md)
- [Story treatment and pilot screenplay](production/pilot-screenplay.md)
- [Character and visual continuity guide](production/characters.md)
- [90-second trailer shot plan](production/trailer-plan.md)
- [Trailer timing manifest](production/trailer.json)
- [Research, consent and release checklist](production/editorial-policy.md)
- [Trailer assembly tool](tools/assemble_trailer.py)

## Background
During the War of 1812, formerly enslaved people joined the British Colonial Marines in pursuit of freedom. Families settled in southern Trinidad in 1815–1816, forming the communities now associated with the Company Villages. The [National Archives of Trinidad and Tobago](https://www.natt.gov.tt/node/191) and [NALIS](https://www.nalis.gov.tt/resources/tt-content-guide/merikins/) provide historical context. Settlement details, exact geography and individual stories will be checked with archival specialists and descendants.

## Production status

- [x] Historical source discovery and concept development
- [x] First AI-generated opening scene and edited concept teaser
- [x] Draft pilot structure, fictional character guide and trailer plan
- [ ] Descendant consultation and historical review
- [ ] Voice-over, full trailer scenes and licensed soundtrack
- [ ] Final edited pilot, accessibility captions and review

## Assemble the planned trailer locally
Install Python 3 and FFmpeg (including ffprobe). Place rights-cleared shot clips in a local `clips/` folder with names matching the manifest. Run:

```bash
python tools/assemble_trailer.py --manifest production/trailer.json --clips clips --output renders/trailer.mp4
```

Optionally supply an approved, exactly timed narration/mix with `--audio path/to/mix.wav`. The assembler rejects missing/short clips rather than silently inventing material. It does not generate footage or voices. The output excludes the original clip audio unless an approved mix is supplied. Larger masters and confidential interview material should be housed outside this public repository.

**Editorial status:** development draft. No endorsement by any archive, descendant community or institution is claimed. The public repository is not a license to redistribute film assets or third-party archival materials. Rights clearance is required before further public distribution.
