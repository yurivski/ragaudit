# ragaudit

Prepara documentos para uso em sistemas de busca e IA (RAG): mascara dados
pessoais com o [anonbr](https://github.com/yurivski/anonbr), indexa o texto
mascarado no PostgreSQL com pgvector e gera um relatório de auditoria do que
foi mascarado e do que ainda sobrou.

*English:* Prepares documents for RAG systems by masking personal data
(CPF, CNPJ, e-mail, phone) with anonbr, indexing the masked text in
PostgreSQL + pgvector, and producing an audit report of what was masked and
what is left.

**Status:** em desenvolvimento.
