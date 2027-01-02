Everything below is in the open: a journal that keeps evidence so a verdict can be rebuilt, a bench that tests scanners against answers known in advance, and pull requests merged into other people's projects.

It comes from signing off systems since 2012: first as a test engineer, then building and leading quality functions at VK, in Yandex Advertising and at JetBrains.

**My repositories**

- [tabla](https://github.com/bobeleva/tabla.tech): a verdict you can rebuild without asking its author. Every record, file and copy given out is a signed, chained event in an append-only journal, and a checkpoint across the journals can be stamped by a time-stamping authority. Each claim is confirmed, refuted or left open from those events alone. Its public sample is the due diligence memo from [rotormachine.com](https://rotormachine.com) (the target in it is fictional); the figures the memo derives are rebuilt from the records, and CI fails when one differs.
- [planted](https://github.com/bobeleva/planted): known keys, certificates and settings planted in containerised cases (TLS servers, keys on disk, Java keystores, Kubernetes Secrets, ConfigMaps and a kubeconfig, Python and Node code), each checked inside its image. A scanner's findings are scored by what it found and where. v0 measures what a tool finds, not what it invents: there are no decoys yet, so the scores do not rank tools. Its trace upstream: after [a report from the bench](https://github.com/cdxgen/cdxgen/issues/5138), [cdxgen 13.12.0](https://github.com/cdxgen/cdxgen/releases/tag/v13.12.0) names all 128 certificates of that collection in an image scan, where it named 78 to 121 before, and [five planted cases](https://github.com/cdxgen/cdxgen/commit/39bf6186b89a162d230aa206d14b5009307c5cf2) now sit in cdxgen's own crypto corpus.

**Upstream**

Made with Claude; see *Working with Claude* below.

<!-- upstream:start -->

Pull requests to projects I don't own, listed from the GitHub API by a nightly job.

*Merged*

- [intuitem/ciso-assistant-community #5814](https://github.com/intuitem/ciso-assistant-community/pull/5814) — feat(lib): add the arabic text to nca ecc-1:2018 (merged 2027-01-01)
- [intuitem/ciso-assistant-community #5815](https://github.com/intuitem/ciso-assistant-community/pull/5815) — feat(lib): add the arabic text to nca ccc-1:2020 (merged 2027-01-01)
- [intuitem/ciso-assistant-community #5811](https://github.com/intuitem/ciso-assistant-community/pull/5811) — fix(lib): complete article 21(1) in the nis 2 directive library and update its workbook (merged 2027-01-01)
- [cbomkit/cbomkit #502](https://github.com/cbomkit/cbomkit/pull/502) — CLI: Test a mixed P-256 and ML-DSA JWK Set in directory and image scans (merged 2026-12-31)
- [intuitem/ciso-assistant-community #5712](https://github.com/intuitem/ciso-assistant-community/pull/5712) — fix(i18n): show Arabic and Urdu descriptions from right to left (merged 2026-12-28)
- [intuitem/ciso-assistant-community #5717](https://github.com/intuitem/ciso-assistant-community/pull/5717) — fix(mapping): count only assessable requirements when choosing the path
 (merged 2026-12-28)
- [cbomkit/cbomkit #498](https://github.com/cbomkit/cbomkit/pull/498) — CLI: Detect ML-DSA keys in JSON Web Keys (RFC 9964) (merged 2026-12-28)
- [intuitem/ciso-assistant-community #5706](https://github.com/intuitem/ciso-assistant-community/pull/5706) — feat(lib): map NCA CSCC-1:2019 to CSCC-2:2026 (merged 2026-12-28)
- [intuitem/ciso-assistant-community #5708](https://github.com/intuitem/ciso-assistant-community/pull/5708) — feat(mapping): show the description of a mapping before it is applied (merged 2026-12-27)
- [intuitem/ciso-assistant-community #5705](https://github.com/intuitem/ciso-assistant-community/pull/5705) — fix(mapping): show the annotation of a mapping link in the audit (merged 2026-12-26)
- [intuitem/ciso-assistant-community #5704](https://github.com/intuitem/ciso-assistant-community/pull/5704) — feat(lib): add NCA CSCC-2:2026, in English and Arabic (merged 2026-12-26)
- [intuitem/ciso-assistant-community #5703](https://github.com/intuitem/ciso-assistant-community/pull/5703) — feat(lib): map NCA ECC-1:2018 to ECC-2:2024 (merged 2026-12-26)
- [intuitem/ciso-assistant-community #5702](https://github.com/intuitem/ciso-assistant-community/pull/5702) — feat(lib): map NCA CCC-1:2020 to CCC-2:2024 (merged 2026-12-26)
- [intuitem/ciso-assistant-community #5685](https://github.com/intuitem/ciso-assistant-community/pull/5685) — feat(library): add NCA CCC-2:2024, Saudi Arabia's cloud cybersecurity controls (merged 2026-12-25)
- [XML-Security/signxml #358](https://github.com/XML-Security/signxml/pull/358) — Raise InvalidInput when an RSA or EC key does not match the signature method (merged 2026-12-21)
- [cbomkit/cbomkit-theia #299](https://github.com/cbomkit/cbomkit-theia/pull/299) — fix(certificates): read TRUSTED and X509 CERTIFICATE PEM blocks (merged 2026-12-18)
- [cbomkit/cbomkit-theia #297](https://github.com/cbomkit/cbomkit-theia/pull/297) — fix(pem): find PEM blocks embedded in YAML and JSON (merged 2026-12-18)
- [XML-Security/signxml #313](https://github.com/XML-Security/signxml/pull/313) — Name exclusive c14n in XAdES SignedProperties and KeyInfo references (merged 2026-12-18)
- [pysmt/pysmt #916](https://github.com/pysmt/pysmt/pull/916) — Stop get\_values() recursing in SmtLibBasicSolver (#904) (merged 2026-12-15)
- [boxed/mutmut #692](https://github.com/boxed/mutmut/pull/692) — fix(trampoline): keep \_\_defaults\_\_ and \_\_kwdefaults\_\_ of mutated functions (merged 2026-12-14)

<details><summary>Open (31)</summary>

- [intuitem/ciso-assistant-community #5819](https://github.com/intuitem/ciso-assistant-community/pull/5819) — feat(lib): add the arabic text to nca otcc-1:2022 (opened 2027-01-01)
- [intuitem/ciso-assistant-community #5812](https://github.com/intuitem/ciso-assistant-community/pull/5812) — feat(lib): add the arabic text to nca cscc-1:2019 (opened 2027-01-01)
- [apache/tika #3816](https://github.com/apache/tika/pull/3816) — \[TIKA-5155\] doc: count blank paragraphs in numbered lists (opened 2026-12-31)
- [apache/tika #3815](https://github.com/apache/tika/pull/3815) — \[TIKA-5154\] docx: do not count an empty paragraph that holds only a section break (opened 2026-12-31)
- [apache/tika #3814](https://github.com/apache/tika/pull/3814) — \[TIKA-5152\] Fix doc and docx list numbers after z, after 09 and in legal numbering (opened 2026-12-30)
- [aboutcode-org/license-expression #150](https://github.com/aboutcode-org/license-expression/pull/150) — Update license list to SPDX 3.29 #118 (opened 2026-12-30)
- [linuxscout/pyarabic #135](https://github.com/linuxscout/pyarabic/pull/135) — Fix the normalize\_alef() docstring (opened 2026-12-28)
- [apache/poi #1803](https://github.com/apache/poi/pull/1803) — HWPF: give each part of a multilevel list number the format of its level (opened 2026-12-28)
- [apache/poi #1800](https://github.com/apache/poi/pull/1800) — HWPF: apply paragraph properties inherited from the base style (opened 2026-12-28)
- [apache/poi #1798](https://github.com/apache/poi/pull/1798) — XWPF: an on/off element without a value is on, and one set to false is off (opened 2026-12-28)
- [apache/poi #1797](https://github.com/apache/poi/pull/1797) — XWPFRun: a form check box shows the state it was left in, not its default (opened 2026-12-28)
- [open-quantum-safe/liboqs-python #181](https://github.com/open-quantum-safe/liboqs-python/pull/181) — Keep repr() working after free() (opened 2026-12-25)
- [kz26/PyExcelerate #363](https://github.com/kz26/PyExcelerate/pull/363) — Raise on save for characters that XML does not allow (opened 2026-12-24)
- [aboutcode-org/scancode-toolkit #5701](https://github.com/aboutcode-org/scancode-toolkit/pull/5701) — Report Maven compile dependencies as runtime and not optional (opened 2026-12-23)
- [NVIDIA/garak #2736](https://github.com/NVIDIA/garak/pull/2736) — Record detectors that fail to load in the report and digest (opened 2026-12-22)
- [aboutcode-org/scancode-toolkit #5674](https://github.com/aboutcode-org/scancode-toolkit/pull/5674) — Include top-level dependencies in CycloneDX output #3878 (opened 2026-12-21)
- [LibraryOfCongress/bagit-python #214](https://github.com/LibraryOfCongress/bagit-python/pull/214) — Select the Ruff rules explicitly so the CI lint job passes (opened 2026-12-21)
- [prowler-cloud/prowler #13881](https://github.com/prowler-cloud/prowler/pull/13881) — fix(aws): correct the title and links of kms\_key\_not\_publicly\_accessible (opened 2026-12-19)
- [npm/cli #10492](https://github.com/npm/cli/pull/10492) — fix(sbom): make SPDX output pass SPDX 2.3 validation (opened 2026-12-18)
- [python-openxml/python-docx #1678](https://github.com/python-openxml/python-docx/pull/1678) — fix: write zip members with a fixed 1980-01-01 timestamp (opened 2026-12-18)
- [python-openxml/python-docx #1677](https://github.com/python-openxml/python-docx/pull/1677) — parfmt: add ParagraphFormat.bidi (opened 2026-12-18)
- [python-openxml/python-docx #1676](https://github.com/python-openxml/python-docx/pull/1676) — fix: include text of inline content controls in Paragraph.text (opened 2026-12-18)
- [opensanctions/followthemoney #430](https://github.com/opensanctions/followthemoney/pull/430) — ftm map / map-csv: fail when the mapping file contains no queries (opened 2026-12-18)
- [pudo/prefixdate #6](https://github.com/pudo/prefixdate/pull/6) — Read dates written with non-ASCII decimal digits (opened 2026-12-18)
- [LibraryOfCongress/bagit-python #213](https://github.com/LibraryOfCongress/bagit-python/pull/213) — Find payload files by normalized name when validating checksums (opened 2026-12-18)
- [data-privacy-stack/presidio #2656](https://github.com/data-privacy-stack/presidio/pull/2656) — Add Qatar ID number recognizer (QA\_QID) (opened 2026-12-18)
- [data-privacy-stack/presidio #2655](https://github.com/data-privacy-stack/presidio/pull/2655) — Add Greek AFM and AMKA recognizers (GR\_AFM, GR\_AMKA) (opened 2026-12-18)
- [data-privacy-stack/presidio #2654](https://github.com/data-privacy-stack/presidio/pull/2654) — Add Cyprus Tax Identification Code recognizer (CY\_TIC) (opened 2026-12-18)
- [openvex/vexctl #533](https://github.com/openvex/vexctl/pull/533) — Pin undated statements to the document timestamp in `vexctl add` (opened 2026-12-16)
- [spdx/tools-python #927](https://github.com/spdx/tools-python/pull/927) — \[issue-926\] fix rdf parser: parse package homepage "NOASSERTION" and "NONE" correctly (opened 2026-12-15)
- [CycloneDX/cyclonedx-python-lib #1099](https://github.com/CycloneDX/cyclonedx-python-lib/pull/1099) — feat: XML (de)serialization of `Ikev2TransformTypes` bom-ref lists (opened 2026-12-15)

</details>

<details><summary>Closed without merge (2)</summary>

- [intuitem/ciso-assistant-community #5813](https://github.com/intuitem/ciso-assistant-community/pull/5813) — fix(lib): move the lead sentence of ecc-1 control 4-2-3 back to 4-2-3 (closed 2027-01-01)
- [CycloneDX/cyclonedx-node-npm #1557](https://github.com/CycloneDX/cyclonedx-node-npm/pull/1557) — fix: keep the case of npm package names in PURLs (closed 2026-12-29)

</details>

<!-- upstream:end -->

**Working with Claude**

Here and upstream I work with Claude, an AI coding assistant, as a partner. We choose the problems together,
and I set what counts as checked; Claude writes the code, the tests and the descriptions; nothing goes out
until I have read it, and I answer for it under my name. Each upstream pull request says in its body what
Claude did.

"Who checked it?" is the question I have put to every system I signed off, so here is my answer for this work.
Before a maintainer sees a change, it is reproduced on the project's current code, run through the project's
tests that cover it and checked by a separate review session that has not seen the work and tries to refute it. Then I
read the final text.

[rotormachine.com](https://rotormachine.com)
