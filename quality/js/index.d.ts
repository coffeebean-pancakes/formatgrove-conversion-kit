export type Rule = {column: string, type: 'required'|'unique'|'integer'|'number'|'range'|'date'|'email'|'oneOf'|'length'|'trim', arg?: string}
export type Profile = {name: string, version: 1, rules: Rule[]}
export interface Report {
  status: 'Passed'|'Failed'|'Blocked'
  records: number
  flagged: number
  summary: {rule: number, check: string, issue: string, failures: number}[]
  details: [number,number][]
}
export function validateRows(rows: string[][], profile: Profile): Report
export function validateCsv(text: string, profile: Profile, delimiter?: ','|'\t'): Report
