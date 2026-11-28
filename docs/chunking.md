Fixed-Size Chunking Baseline

Objective

Establish a reproducible baseline for document segmentation before implementing alternative chunking strategies.

Input

The cleaned document text in data/processed/body_text.txt, excluding the table of contents and preliminary document material.

Method

Fixed-size chunking was implemented using word-based segmentation. The document was split into chunks of predefined sizes, with a proportional overlap of 20% between consecutive chunks.

Configurations

Chunk size	Overlap	Stride
100 words	20 words	80 words
250 words	50 words	200 words
500 words	100 words	400 words

Metadata

Each chunk is stored with the following metadata:

* Chunk ID
* Target chunk size
* Overlap
* Starting page
* Ending page
* Chunk text

Results

Chunk size	Overlap	Number of chunks
100	20	112
250	50	45
500	100	23

Observations

Fixed-size chunking provides a reproducible baseline and allows chunk-length effects to be evaluated systematically.

However, chunks may split legal provisions, paragraphs, or sentences across boundaries. This is a potential limitation for retrieval from regulatory documents.

These observations motivate evaluating alternative chunking strategies, including section-based and structure-aware chunking.

No chunking strategy is assumed to be superior in advance. Performance will be assessed empirically using the evaluation dataset.