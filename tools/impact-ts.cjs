const fs=require('node:fs'), path=require('node:path');
const ts=require(process.env.IDEF_TYPESCRIPT || 'typescript');
function analyze(root,target,limit=30){
 root=fs.realpathSync(root); const config=ts.findConfigFile(root,ts.sys.fileExists); let opts={moduleResolution:ts.ModuleResolutionKind.Node10,allowJs:true}; const warnings=[];
 if(config && path.dirname(config)===root){const c=ts.readConfigFile(config,ts.sys.readFile); if(c.error) throw Error('invalid config'); const p=ts.parseJsonConfigFileContent(c.config,ts.sys,root); opts={...opts,...p.options}; warnings.push(...p.errors.map(e=>ts.flattenDiagnosticMessageText(e.messageText,' ')));}
 const files=ts.sys.readDirectory(root,['.ts','.tsx','.js','.jsx','.mts','.cts'],['**/node_modules/**','**/.*/**','**/dist/**','**/build/**']);
 const rel=f=>path.relative(root,f).split(path.sep).join('/'); const graph={}, symbols={}; const known=new Set(files.map(rel));
 for(const f of files){const k=rel(f); graph[k]=[]; symbols[k]=[]; const s=ts.createSourceFile(f,fs.readFileSync(f,'utf8'),ts.ScriptTarget.Latest,true); for(const d of s.parseDiagnostics||[]) warnings.push(k+': syntax error');
 function edge(n){if(!n||!ts.isStringLiteralLike(n)){warnings.push(k+': nonliteral import');return;} const r=ts.resolveModuleName(n.text,f,opts,ts.sys).resolvedModule; if(r&&known.has(rel(r.resolvedFileName))) graph[k].push(rel(r.resolvedFileName)); else if(!r) warnings.push(k+': unresolved '+n.text);}
 function visit(n){if(ts.isImportDeclaration(n)||ts.isExportDeclaration(n)){if(n.moduleSpecifier)edge(n.moduleSpecifier);} else if(ts.isImportEqualsDeclaration(n)&&ts.isExternalModuleReference(n.moduleReference))edge(n.moduleReference.expression); else if(ts.isCallExpression(n)&&(n.expression.kind===ts.SyntaxKind.ImportKeyword||n.expression.getText(s)==='require'))edge(n.arguments[0]); ts.forEachChild(n,visit);} visit(s);
 for(const n of s.statements){if(n.name&&ts.isIdentifier(n.name))symbols[k].push(n.name.text); if(ts.isVariableStatement(n))for(const d of n.declarationList.declarations)if(ts.isIdentifier(d.name))symbols[k].push(d.name.text); } graph[k]=[...new Set(graph[k])].sort(); }
 if(!known.has(target))throw Error('unknown target'); const seen=new Set([target]), queue=[target]; while(queue.length){const x=queue.shift();for(const k of Object.keys(graph).sort())if(graph[k].includes(x)&&!seen.has(k)){seen.add(k);queue.push(k);}}
 const ordered=[...seen]; return {typescript:ts.version,target,affected:ordered.slice(1),map:ordered.slice(0,limit).map(file=>({file,symbols:symbols[file],imports:graph[file]})),omitted:Math.max(0,ordered.length-limit),warnings,scope:'static module edges only; no runtime or symbol-level dependency guarantee'};
}
module.exports={analyze}; if(require.main===module)console.log(JSON.stringify(analyze(process.argv[2],process.argv[3]),null,2));
