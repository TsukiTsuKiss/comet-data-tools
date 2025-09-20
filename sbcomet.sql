SELECT
  '' AS "番号",
  TRIM(SUBSTR(column13, 1, INSTR(column13, '(')-1)) AS "符号",
  TRIM(SUBSTR(column13, INSTR(column13, '(')+1, INSTR(column13, ')') - INSTR(column13, '(')-1)) AS "名称(和)",
  column2 AS "近日点通過(年)",
  column3 AS "近日点通過(月)",
  column4 AS "近日点通過(日)",
  column7 AS "近日点引数(ω)",
  column5 AS "昇降点黄経(Ω)",
  column9 AS "軌道傾斜角(i)",
  column8 AS "近日点距離(q)",
  column6 AS "離心率(e)",
  TRIM(SUBSTR(column13, INSTR(column13, '(')+1, INSTR(column13, ')') - INSTR(column13, '(')-1)) AS "名称(英)"
FROM cometEls
WHERE 
     column13 LIKE 'C/2024 E1%'
  or column13 LIKE 'C/2025 A6%'
  or column13 LIKE 'C/2025 F2%'
  or column13 LIKE 'C/2025 K1%'
  or column13 LIKE 'C/2025 R2%'
  or column13 LIKE 'C/2025 N1%'
;

