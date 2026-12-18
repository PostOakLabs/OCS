-- note-filter.lua: maps NOTE.md onto the AASTeX 7 front matter without
-- changing any text. First H1 -> title; the author paragraph is set by the
-- template's AASTeX author block (same text); the "Abstract" section -> abstract;
-- every remaining "## N. Heading" becomes an unnumbered \section (the number
-- is already part of the heading text).
-- AASTeX 7.0.1 rejects pandoc's longtable column spec, so the one table is
-- written as a plain tabular with the cell text unchanged.
local function cell_tex(c)
  return (pandoc.write(pandoc.Pandoc(c.contents), 'latex'):gsub('%s+$', ''))
end
function table_to_tabular(t)
  -- AASTeX 7.0.1 rejects p{} column types, so header cells are parboxes.
  local widths = {'0.06', '0.05', '0.08', '0.12', '0.10', '0.12', '0.22'}
  local lines = {'\\begin{center}\\footnotesize',
    '\\begin{tabular}{lllcccl}', '\\hline\\hline'}
  for _, r in ipairs(t.head.rows) do
    local cells = {}
    for k, c in ipairs(r.cells) do
      table.insert(cells, '\\parbox[t]{' .. widths[k] .. '\\textwidth}{\\raggedright\\strut ' .. cell_tex(c) .. '\\strut}')
    end
    table.insert(lines, table.concat(cells, ' & ') .. ' \\\\')
  end
  table.insert(lines, '\\hline')
  for _, body in ipairs(t.bodies) do
    for _, r in ipairs(body.body) do
      local cells = {}
      for _, c in ipairs(r.cells) do table.insert(cells, cell_tex(c)) end
      table.insert(lines, table.concat(cells, ' & ') .. ' \\\\')
    end
  end
  table.insert(lines, '\\hline')
  table.insert(lines, '\\end{tabular}\\end{center}')
  return pandoc.RawBlock('latex', table.concat(lines, '\n'))
end

function Pandoc(doc)
  local blocks = doc.blocks
  local meta = doc.meta
  local out = pandoc.List()
  local i = 1
  local state = 'start'
  local abstract = pandoc.List()
  local paras = 0
  while i <= #blocks do
    local b = blocks[i]
    if state == 'start' and b.t == 'Header' and b.level == 1 then
      meta.title = pandoc.MetaInlines(b.content)
    elseif state == 'start' and b.t == 'Para' and paras == 0 then
      meta.authorline = pandoc.MetaInlines(b.content); paras = 1
    elseif state == 'start' and b.t == 'Para' and paras == 1 and pandoc.utils.stringify(b.content):sub(1, 4) == 'DOI:' then
      meta.doi = pandoc.MetaInlines(b.content); paras = 2
    elseif b.t == 'Header' and b.level == 2 and pandoc.utils.stringify(b.content) == 'Abstract' then
      state = 'abstract'
    elseif state == 'abstract' and b.t ~= 'Header' then
      abstract:insert(b)
    else
      state = 'body'
      if b.t == 'Header' then b.level = b.level - 1; b.classes:insert('unnumbered') end
      if b.t == 'Table' then b = table_to_tabular(b) end
      out:insert(b)
    end
    i = i + 1
  end
  meta.abstract = pandoc.MetaBlocks(abstract)
  return pandoc.Pandoc(out, meta)
end
