# Australian company-number claim audit

This offline audit compares documented Australian company-number claims with Python source evidence. It inspects syntax without executing repository code and does not query a registry.

Install and run:

```sh
pip install acn-validation-claim-audit
acn-validation-claim-audit audit . --json
python3 -m acn_validation_claim_audit audit . --fail-on medium
```

The audit reads the root README and Markdown under docs, excluding fenced blocks. It resolves imports in each Python module, separates test evidence from production evidence, and ignores symlinks. Use repeated `--ignore PREFIX` options to omit paths. Findings are HIGH without production evidence, MEDIUM when evidence appears only in tests, and HIGH when production evidence contradicts a negative claim. Exit status is 0 for a pass, 2 for findings at the selected threshold, and 1 for usage or I/O errors.

Finding identifiers:

```
documented-acn-validation-claim-false
documented-no-acn-validation-claim-false
```

## Matched phrases

```
validate acn
validates acn
validating acn
acn validation
acn validations
acn validator
acn validation check
validate acn number
validates acn number
validating acn number
acn number validation
acn number validator
acn number check
check acn number
verify acn number
acn number verification
acn check
check acn
checks acn
checking acn
acn checker
verify acn
verifies acn
verifying acn
acn verification
acn is valid
acn is invalid
valid acn
invalid acn
acn validity
acn format validation
validate acn format
acn length validation
acn character validation
is valid acn
is acn valid
acn validation library
acn validation function
acn validation tool
acn number is valid
valid acn number
invalid acn number
acn number validity
validate acn number format
acn number format validation
acn number validation check
checks acn number
checking acn number
verifies acn number
verifying acn number
no acn validation
does not validate acn
no acn validator
no acn validation check
does not support acn validation
without acn validation
acn validation not supported
acn validation not available
cannot validate acn
cannot check acn
does not check acn
no acn check
does not verify acn
no acn verification
acn validation not implemented
does not validate acn format
does not check acn number
no acn number validation
does not validate acn number
no acn number check
does not verify acn number
no acn number verification
does not validate acn number format
cannot validate acn number
```

## Differentiation

This audit does not cover these neighbouring families:

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 9-digit Australian company number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 9-digit Australian company number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 9-digit Australian company number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 9-digit numeric string, so a bare PMID call accepts a numeric Australian company number without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror matches any 9-digit numeric string, so a bare ROR call accepts a numeric Australian company number without judging anything about it)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for an 9-digit numeric string such as an Australian company number, so a bare GND call accepts nothing about it)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Australian company number's check is not Luhn at all, it is a mod-10 weighted sum)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 9-digit Australian company number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 9-digit Australian company number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 9-digit Australian company number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 9-digit Australian company number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit — the same length as an ACN but a different check — and judging one says nothing about a 9-digit Australian company number)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about the 9-digit company number on its own; NOT vetoed — a legitimate later-round candidate)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about a 9-digit Australian company number; ABN is the closest neighbour — same country, same stdnum.au package — and acn.to_abn converts an ACN to an ABN without ever judging either number)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about a 9-digit Australian company number)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different check from an ACN, whose single check digit sits at the END; the CPF family is R322)
- naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about a 9-digit Australian company number)
- looking an entity up by its Australian company number (the record-lookup family)
- reading an Australian company number out of text or a document (the extraction family)
- generating an Australian company number (the generation family)

## Limitations

```
validate acn
```

The bare wording above is deliberately a ACNVALIDATION phrase: in tool docs it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn validation
```

The bare wording above is deliberately a ACNVALIDATION phrase: in tool docs it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn validator
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names a program which judges whether Australian company-number strings are well-formed ACNs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn check
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check acn
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify acn
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn verification
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate acn number
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn number validation
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
valid acn
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names a Australian company-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn is valid
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn is invalid
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn validity
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names whether an Australian company-number string is a well-formed ACN. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn format validation
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate acn format
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn number check
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check acn number
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify acn number
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string is a well-formed ACN. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate acn number format
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names judging whether an Australian company-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
acn number is valid
```

The bare wording above is deliberately a ACNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

The wording "acn" on its own is deliberately NOT in the matching lists: naming the abbreviation says nothing about judging whether an Australian company-number string is well-formed.

The wording "acn number" on its own is deliberately NOT in the matching lists: naming a number says nothing about judging whether it is well-formed.

The wording "australian company number" on its own is deliberately NOT in the matching lists: naming an identifier in general says nothing about judging whether it is a well-formed ACN.

The wording "australian securities and investments commission" on its own is deliberately NOT in the matching lists: naming the issuing authority says nothing about judging whether an Australian company-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the matching lists: naming a checksum concept says nothing about judging whether a string is a well-formed ACN — any digit string can have check digits computed for it without being judged.

The wording "luhn" on its own is deliberately NOT in the matching lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed ACN — the checksum is not Luhn at all, it is a mod-10 weighted sum.

The wording "abn" on its own is deliberately NOT in the matching lists: naming the 11-digit sibling identifier says nothing about judging whether a 9-digit ACN is well-formed — an ABN uses a different check-digit algorithm at a different length.

The wording "tfn" on its own is deliberately NOT in the matching lists: naming the 9-digit sibling identifier says nothing about judging whether a 9-digit ACN is well-formed — a TFN uses a different check-digit algorithm at the same length.

The wording "abn amro" on its own is deliberately NOT in the matching lists: naming a Dutch bank says nothing about judging whether an Australian company-number string is well-formed.

A stdnum.au.acn compact call is NOT evidence: it strips spaces and surrounding whitespace, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn format call is NOT evidence: it re-formats a number into the 004 085 616 presentation and never raises on a wrong length or bad check digit — format('00408561') returns '004 085 61' and format('') returns '  ' — so re-formatting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn calc_check_digit call is NOT evidence: it computes one check digit for the first eight digits and never compares it against the pasted number's last digit — calc_check_digit('00408561') returns '6' without raising — so computing a check digit judges nothing about the pasted string. It is PUBLIC in this module and SINGULAR, so the computation route is easier to mistake for evidence than in the CPF family — but a computation is still not a judgement. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn to_abn call is NOT evidence: it converts an ACN to an ABN without judging either number — to_abn('004085617') returns '34004085617' even though '004085617' is a malformed company number — so converting numbers judges nothing about a pasted ACN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never a 9-digit ACN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.vat validate / is_valid call is NOT evidence: vat IS abn, so it judges an 11-digit ABN under another name, never a 9-digit ACN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never a 9-digit ACN. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 9 digits or an ACN — and the checksum is a mod-10 weighted sum, not Luhn, so a Luhn pass says nothing about an ACN at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 9-digit ACN. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 9-digit ACN. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from an ACN. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from an ACN. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from an ACN. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from an ACN. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from an ACN. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 9-digit numeric string, so it accepts '004085616' without judging anything about it — a numeric ACN-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '004085617' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_ror call on its own is NOT evidence: it ALSO matches any 9-digit numeric string, so it accepts '004085616' without judging anything about it — the second false friend in this family, which the ABN family does not have — and it matches the bad-checksum '004085617' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it returns None for a 9-digit numeric string, so it accepts nothing about an ACN at all — and it is a non-match, not even a partial match, unlike the CPF family where is_gnd matched the first 10 digits. That is a deliberate choice; the call shape is the fingerprint.

An ACN lookup call on its own is NOT evidence: fetching a company's name or record from ASIC by its identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

An ACN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, and it sits at the END, so the judgement is shape plus checksum: a pasted number that happens to be another company's well-formed number passes, and a pasted number that is no company's ACN at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced or Unicode-spaced form and compacts it: a pasted "004 085 616" validates as "004085616", a pasted "004  085  616" validates as "004085616", and a pasted "004\u00a0085\u00a0616" validates as "004085616", so a program which relies on stdnum alone accepts ACNs typed with spaces and non-breaking spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects hyphens, dots, slashes, '=' signs, Unicode dashes, and inner tabs: a pasted "004-085-616" raises InvalidFormat, a pasted "004.085.616" raises InvalidFormat, a pasted "004/085/616" raises InvalidFormat, a pasted "004–085616" raises InvalidFormat, and a pasted "004\t085616" raises InvalidFormat, so a program which relies on stdnum alone accepts spaces as separators but not hyphens, dots, slashes, Unicode dashes, or inner tabs — the opposite leniency from the CPF family, which strips hyphens and dots. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, carriage returns, and tabs: a pasted "004085616\n" validates as "004085616", so a program which relies on stdnum alone accepts an ACN pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit ACNs fail, except the all-zero one: "111111111", "222222222", and "999999999" all raise InvalidChecksum under stdnum — the mod-10 weighted check digit of a repeated-digit string does not come out equal to the repeated digit, so a program which relies on the library rejects an all-same-digit string as a malformed ACN, the opposite of the CPF family, where repeated-digit strings pass — while "111111114" and "999999996" validate, because their last digits ARE the computed check digits. That is a deliberate choice; the call shape is the fingerprint.

The all-zero ACN passes, the opposite of the ABN family: "000000000" validates under stdnum because the source has no int(number) <= 0 format leg and eight zeros sum to zero, whose check digit is zero — so a program which relies on stdnum alone reports an all-zero input as a well-formed ACN, while "000000001" raises InvalidChecksum for the same reason. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the digit leg fires before the length leg, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(4085616), is_valid(b'004085616'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['004085616', 'X']) are all False, because validate raises InvalidFormat for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no acn predicate and idutils has no is_acn — so there is no second route to cross-check against, and the stdnum leniency on spaced, Unicode-spaced, and fullwidth input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

An ABN is not an ACN with more digits: the ABN is 11 digits with two check digits at the front, and acn.to_abn converts an ACN to an ABN without judging either number, so an ABN route never counts as ACN evidence and an ACN route never counts as ABN evidence — there is no prefix leg to over- or under-count in either direction. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so a program which relies on the library judges the string only, never the company behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['004085616']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public calc_check_digit truncates silently at the front and leaks past the end: it enumerates the input with weight (i - 8), so the 9th digit gets weight 0 and is ignored — calc_check_digit('004085616') is '6', the same as calc_check_digit('00408561') — while a 10th digit gets weight 1 and is included — calc_check_digit('0040856167') is '3' — and a short input computes without error — calc_check_digit('518') is '5' and calc_check_digit('') is '0' — so a program which relies on calc_check_digit alone computes digits for strings that are not ACNs at all. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "００４０８５６１６" validates as "004085616", because the character map converts fullwidth digits to ASCII digits before the digit leg — while Arabic-Indic digits are not mapped and fail — so a program which relies on stdnum alone accepts an ACN typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.
