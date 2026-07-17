# Tri9T AI Engineering Internship Assignment
# Approach Document

## 1. OCR and Document Parsing Approach

The assignment update required direct processing of the PDF document instead of a markdown file.

The provided CT-200 document contained machine-readable text, therefore a text extraction strategy was selected instead of a full OCR pipeline.

For a production implementation, the following approach would be preferred:

- PyMuPDF for text extraction
- OCR fallback using Tesseract for scanned pages
- Layout-aware extraction for tables and figures

This hybrid approach provides robustness against real-world engineering documents containing mixed content.

---

## 2. Hierarchy Reconstruction Strategy

The document hierarchy was reconstructed using numbered section identifiers such as:

- 1
- 1.1
- 1.2
- 2
- 2.1
- 2.1.1.1

These identifiers naturally define parent-child relationships.

Example:

```
2
└── 2.1
    └── 2.1.1.1
```

Each node stores:

- Node ID
- Heading
- Level
- Content Hash
- Version Information

---

## 3. Structural Inconsistencies Observed

Several irregularities were identified in the CT-200 document:

- Deep hierarchy levels such as 2.1.1.1
- Repeated section names such as Error Codes
- Cross references between sections
- Tables embedded inside sections
- Safety information embedded inside normal paragraphs

These cases require additional validation to avoid incorrect parent-child assignments.

---

## 4. Initial Failures

The initial implementation failed to:

- Preserve all hierarchy levels.
- Detect semantic changes across versions.
- Handle duplicate section names correctly.

---

## 5. Validation Strategy

Validation was performed using:

- Manual inspection
- API verification
- Hash comparison
- Version comparison checks

Swagger documentation was used to verify API behavior.

---

## 6. Version Matching Strategy

Version matching was implemented using:

- Section identifiers
- Content comparison
- SHA256 hashes

If content changes between versions, the node is marked as modified.

### Known Failure Mode

If a section is renamed while preserving its meaning, hash comparison will incorrectly classify it as changed.

Semantic similarity models could improve this behavior in future versions.

---

## 7. LLM Prompt Design

The LLM receives:

- Selected node content
- Section identifiers
- Version information

The expected output format contains:

- Test case ID
- Test steps
- Expected result

Structured JSON output validation would be used in production.

---

## 8. Handling Malformed LLM Responses

Potential failures include:

- Missing fields
- Invalid JSON
- Hallucinated requirements

The preferred strategy is:

1. Validate schema.
2. Retry generation once.
3. Return an error if validation fails again.

---

## 9. Staleness Detection Strategy

Generated test cases retain references to:

- Source node ID
- Source document version
- Source content hash

If the source content changes, generated outputs are marked as stale.

This ensures traceability between generated QA artifacts and the originating requirements.

---

# Decision Log

## What is the most likely silent failure?

Incorrect hierarchy reconstruction is the most dangerous silent failure because it can propagate incorrect traceability without generating an error.

This would be detected using manual validation and hierarchy consistency checks.

---

## Where was simplicity chosen over correctness?

Hash-based matching was selected instead of semantic matching because of implementation time constraints.

The first failure in production would likely occur when sections are renamed but remain semantically identical.

---

## What input was intentionally not handled?

Image-only scanned PDFs were not supported in this implementation.

If encountered, the system would require OCR preprocessing before ingestion.

---

# Future Improvements

- OCR integration
- SQLite persistence
- MongoDB storage
- Semantic version matching
- Vector search
- LLM integration using OpenAI or Gemini