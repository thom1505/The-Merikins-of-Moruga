# The Merikins of Moruga
**A journey toward freedom. A legacy in Trinidad.**

An independently developed historical drama with documentary elements, centred on Merikin heritage in southern Trinidad. Episode 1, **A Place to Call Our Own**, has a complete 1,558-word development screenplay, with an estimated runtime of 12 minutes 42 seconds. It combines original fictional reconstruction and sourced documentary narration; consented descendant interviews can enrich a later cut.

## Watch Arrival in Fifth Company
[Watch on the film website](https://thom1505.github.io/The-Merikins-of-Moruga/#watch) or [download the 47-second cinematic short](film/arrival-in-fifth-company.mp4).

The short combines the opening footage with new moving scenes of a fictional family arriving and establishing a settlement. The public web version is 480p H.264/AAC for mobile playback. A 720p master is retained in the production project. It is a dramatic reconstruction, not archival footage or the completed episode.

[Production and review notes](production/fifth-company-short-release.md).

## Watch the first concept teaser
[Play or download the 16-second concept teaser](film/merikins-concept-teaser.mp4).

The teaser is an AI-generated visual reconstruction produced with HeyGen Video 1 and edited with FFmpeg. It is not archival footage, not a portrayal of identified people, and not the completed film. The location and vessel are illustrative, not verified depictions of an actual landing. The wider film remains in development.

## Production files

- [Historical evidence register](research/sources.md)
- [Episode 1 — full screenplay and timing board (12:42 estimated)](production/episode-01-screenplay.md)
- [Original pilot treatment and outline](production/pilot-screenplay.md)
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
- [x] Full Episode 1 screenplay and timed production board
- [x] First 47-second cinematic short — Arrival in Fifth Company
- [ ] Screenplay approval and recorded table read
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
