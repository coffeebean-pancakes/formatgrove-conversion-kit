#!/usr/bin/env node
'use strict'
const fs=require('node:fs')
const {validateCsv}=require('./index.cjs')
function read(file,limit){
  const stats=fs.statSync(file)
  if(!stats.isFile()||stats.size>limit)throw Error('Invalid file')
  return new TextDecoder('utf8',{fatal:true}).decode(fs.readFileSync(file))
}
function check(data,rules){
  return validateCsv(read(data,5000000),JSON.parse(read(rules,128000)),/\.tsv$/i.test(data)?'\t':',')
}
if(require.main===module){
  try{
    if(process.argv.length!==4)throw Error()
    const result=check(...process.argv.slice(2))
    process.stdout.write(JSON.stringify(result)+'\n')
    process.exitCode={Passed:0,Failed:1,Blocked:2}[result.status]
  }catch{
    console.error('Usage: formatgrove-quality DATA.csv RULES.json. Check file sizes, encoding, headers and rules.')
    process.exitCode=2
  }
}
module.exports={check}
