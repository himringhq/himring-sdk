import { readFile } from 'node:fs/promises'
import { join } from 'node:path'
import openapiTS from 'openapi-typescript'
import ts from 'typescript'
import { EXTENSIBLE_ENUM, openDocumentResponses } from './response-schema.ts'
import { DOCUMENT_FILES, type DocumentName, SPEC_DIRECTORY } from './spec-model.ts'

export const DOCUMENT_TYPE_FILES: Readonly<Record<DocumentName, string>> = {
  api: 'api-document.ts',
  session: 'session-document.ts',
}

const COMMENT_FREE_PRINTER = ts.createPrinter({ newLine: ts.NewLineKind.LineFeed, removeComments: true })

export async function documentTypesOf(document: DocumentName, directory = SPEC_DIRECTORY): Promise<string> {
  const file = DOCUMENT_FILES[document]
  const source: unknown = JSON.parse(await readFile(join(directory, file), 'utf8'))
  openDocumentResponses(source)
  const nodes = await openapiTS(JSON.stringify(source), {
    alphabetize: true,
    defaultNonNullable: false,
    exportType: false,
    silent: true,
    transform(schema) {
      const values: unknown = Reflect.get(schema, EXTENSIBLE_ENUM)
      if (
        schema.const !== undefined ||
        schema.type !== 'string' ||
        !Array.isArray(values) ||
        !values.every(value => typeof value === 'string')
      ) {
        return undefined
      }
      const { factory } = ts
      return factory.createUnionTypeNode([
        ...values.map(value => factory.createLiteralTypeNode(factory.createStringLiteral(value))),
        factory.createIntersectionTypeNode([
          factory.createKeywordTypeNode(ts.SyntaxKind.StringKeyword),
          factory.createTypeLiteralNode([]),
        ]),
      ])
    },
  })
  const context = ts.createSourceFile(file.replace('.json', '.ts'), '', ts.ScriptTarget.Latest)
  const printed = COMMENT_FREE_PRINTER.printList(ts.ListFormat.MultiLine, ts.factory.createNodeArray(nodes), context)
  return printed.endsWith('\n') ? printed : `${printed}\n`
}
