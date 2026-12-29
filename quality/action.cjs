'use strict'
const fs=require('node:fs')
const path=require('node:path')
const {check}=require('./js/cli.cjs')
function input(key){
  const root=fs.realpathSync(process.env.GITHUB_WORKSPACE)
  const name=process.env['INPUT_'+key]
  if(!name||path.isAbsolute(name))throw Error()
  const file=fs.realpathSync(path.resolve(root,name))
  const relative=path.relative(root,file)
  if(relative.startsWith('..'+path.sep)||path.isAbsolute(relative))throw Error()
  return file
}
try{
  const strict=process.env['INPUT_FAIL-ON-ISSUES']??'true'
  if(!['true','false'].includes(strict))throw Error()
  const {status,records,flagged,summary}=check(input('DATA'),input('RULES'))
  const blocked=summary.filter(r=>r.issue).length
  fs.appendFileSync(process.env.GITHUB_OUTPUT,`status=${status}\nrecords=${records}\nflagged=${flagged}\n`)
  const message=`FormatGrove · ${status} · ${flagged} of ${records} records flagged · ${blocked} blocked rules`
  console.log(message)
  if(process.env.GITHUB_STEP_SUMMARY)fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY,message+'\n')
  if(status==='Blocked'||status==='Failed'&&strict==='true')process.exitCode=1
}catch{
  console.error('::error::Unable to validate. Check workspace paths, encoding, file limits and rules.')
  process.exitCode=1
}
