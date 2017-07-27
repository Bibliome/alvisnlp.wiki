#org.bibliome.alvisnlp.modules.alvisre.AlvisREPrepareCrossValidation

## Synopsis

synopsis

**This module is experimental.**

## Description

synopsis

## Parameters

<a name="cParameter">

### cParameter

Optional

Type: [[Double|converter__java.lang.Double]]



<a name="outDir">

### outDir

Optional

Type: [[OutputDirectory|converter__org.bibliome.util.files.OutputDirectory]]



<a name="relations">

### relations

Optional

Type: [[AlvisRERelations[]|converter__org.bibliome.alvisnlp.modules.alvisre.AlvisRERelations[]]]



<a name="schema">

### schema

Optional

Type: [[DocumentFragment|converter__org.w3c.dom.DocumentFragment]]



<a name="similarityFunction">

### similarityFunction

Optional

Type: [[DocumentFragment|converter__org.w3c.dom.DocumentFragment]]



<a name="terms">

### terms

Optional

Type: [[AlvisRETokens[]|converter__org.bibliome.alvisnlp.modules.alvisre.AlvisRETokens[]]]



<a name="dependencies">

### dependencies

Default value: `org.bibliome.alvisnlp.modules.alvisre.AlvisRERelations@5119fb47`

Type: [[AlvisRERelations|converter__org.bibliome.alvisnlp.modules.alvisre.AlvisRERelations]]



<a name="documentFilter">

### documentFilter

Default value: `true`

Type: [[Expression|converter__alvisnlp.corpus.expressions.Expression]]

Only process document that satisfy this filter.

<a name="folds">

### folds

Default value: `10`

Type: [[Integer|converter__java.lang.Integer]]



<a name="sectionFilter">

### sectionFilter

Default value: `true`

Type: [[Expression|converter__alvisnlp.corpus.expressions.Expression]]

Process only sections that satisfy this filter.

<a name="sectionSeparator">

### sectionSeparator

Default value: `
`

Type: [[String|converter__java.lang.String]]



<a name="sentences">

### sentences

Default value: `org.bibliome.alvisnlp.modules.alvisre.AlvisRETokens@7193666c`

Type: [[AlvisRETokens|converter__org.bibliome.alvisnlp.modules.alvisre.AlvisRETokens]]



<a name="words">

### words

Default value: `org.bibliome.alvisnlp.modules.alvisre.AlvisRETokens@55b7a4e0`

Type: [[AlvisRETokens|converter__org.bibliome.alvisnlp.modules.alvisre.AlvisRETokens]]



