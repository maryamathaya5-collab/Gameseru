#!/bin/sh
# Membuat local/data.js dari database yang sudah diisi 01..03 (butuh psql). Pakai: PGDATABASE=... sh tools/export_local.sh
q(){ psql -Atc "select coalesce(jsonb_agg(to_jsonb(x)),'[]') from ($1) x"; }
{
echo "/* DIHASILKAN OTOMATIS dari database/01-03 — jangan diedit tangan. */"
echo "window.MQ_DATA = {"
echo "regions: $(q 'select * from regions order by sort_order'),"
echo "missions: $(q 'select * from missions order by region_id, number'),"
echo "questions: $(q 'select id,kind,mission_id,region_id,category,grade,qtype,prompt,options,answer,hint,explanation,topic,sort_order,active from questions order by id'),"
echo "badges: $(q 'select * from badges order by sort_order'),"
echo "levels: $(q 'select * from levels order by level'),"
echo "game_rules: $(q 'select key,value,label from game_rules'),"
echo "shop_items: $(q 'select * from shop_items order by sort_order')"
echo "};"
} > local/data.js
