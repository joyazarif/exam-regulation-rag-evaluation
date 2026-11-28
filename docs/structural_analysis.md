# Structural Analysis of the Examination Regulation

## 1. Objective

The objective of this analysis is to identify the structural
organization of the examination regulation and determine how
this structure can be used to design a retrieval-oriented
document segmentation strategy.

## 2. Structural Elements

The document will be examined for the following elements:

- Paragraphs (§)
- Subsections (Absätze)
- Sentences (Sätze)
- Numbered provisions (Nummern)
- Lettered provisions (Buchstaben)
- Tables
- Appendices

## 3. Research Motivation

Conventional text chunking approaches may split documents
at arbitrary character or token boundaries.

In structured regulatory documents, this may separate
provisions from their corresponding headings or split
related legal clauses across chunks.

Preserving document structure may help maintain the
context needed for accurate retrieval and grounded
question answering.

## 4. Structural Inspection

The document contains numbered paragraph headings
beginning with the § symbol.

The detected headings were inspected manually.

Section	Length category	Subsections (Absätze)	Numbered lists	Lettered lists	Tables	Multiple topics
§ [actual number]	Short	Present	Absent	Absent	Absent	No
§ [actual number]	Medium	Present	Present	Absent	Absent	No
§ [actual number]	Long	Present	Present	Absent	Absent	Yes

The inspection was exploratory and involved one section from each length category. The selected sections were used to illustrate differences in structural complexity and are not assumed to be representative of the entire document.

## 5. Proposed Chunking Strategy

Based on the preliminary structural inspection, section-based segmentation is a candidate approach for processing the examination regulation.

The initial strategy will aim to preserve paragraph headings and subsection boundaries. Where a section exceeds the target chunk size, it may be subdivided along its internal structural boundaries while retaining the relevant section context.

This approach is a preliminary design hypothesis and will be evaluated empirically against alternative chunking strategies.


## 6. Preliminary Full-document Structural Analysis

A programmatic analysis was conducted on the extracted regulation text to identify section boundaries and estimate section lengths.

The table of contents was excluded from the analysis. The script detected 31 sections corresponding to the regulation’s numbered paragraphs (§§ 1–31). A false positive associated with a legal reference was eliminated through refinement of the heading detection logic.

6.1 Section Length Distribution

Length category	Word-count threshold	Number of sections
Short	< 150 words	13
Medium	150–399 words	10
Long	≥ 400 words	8
Total		31

The detected sections exhibit substantial variation in length. Eight sections exceed 400 words, while 13 sections contain fewer than 150 words.

6.2 Longest Sections

The longest detected sections include:

Section	Approximate word count
§ 10 Schriftliche Prüfungen	851
§ 6 Prüfungsausschuss	752
§ 22 Bachelor-Arbeit	655
§ 26 Master-Arbeit	654
§ 8 Arten der Prüfungs- und Studienleistungen	618
§ 21 Zulassungsvoraussetzungen zu Prüfungen und Zulassungsverfahren	536
§ 12 Versäumnis, Rücktritt, Täuschung und Ordnungsverstoß	510
§ 23 Studienvoraussetzungen und Studienbeginn	436

6.3 Implications for Chunking

The observed variation in section lengths suggests that section-based segmentation may produce chunks of substantially different sizes.

While shorter sections may be suitable as individual chunks, longer sections may benefit from further subdivision. This motivates evaluating alternative chunking strategies, including fixed-size chunking and structure-aware segmentation.

These observations inform the experimental design but do not establish that any chunking strategy performs better. Retrieval performance will be evaluated empirically.