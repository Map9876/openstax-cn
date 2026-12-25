// 从已译正文与译文层生成上下文一致的中文导航索引 data/i18n/nav.zh.json：
// 章导言「本章大纲」-> 节标题；译文 title 块 -> 普通页标题；前言目录 -> 章/单元标题。
// 前言未列章名时（如 biology-2e / chemistry-2e）用与正文术语一致的章名表补齐，避免机翻孤立词。
import fs from 'node:fs';

const P0 = ['physics', 'chemistry-2e', 'biology-2e', 'concepts-biology'];
const clean = (s) => String(s || '').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const stripNum = (s) => clean(s).replace(/^(?:第\s*\d+\s*章\s*)?\d+(?:\.\d+)*\s*/, '').trim();
const norm = (s) => clean(s).toLowerCase().replace(/[^a-z0-9\u4e00-\u9fff]+/g, '');
const readJson = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const safeRead = (p) => { try { return readJson(p); } catch { return null; } };
const trFile = (book, slug) => `data/translations/${book}/${slug}.json`;
const lis = (html) => [...String(html || '').matchAll(/<li[^>]*>([\s\S]*?)<\/li>/g)]
  .map((m) => clean(m[1])).filter(Boolean);
const secNum = (s) => clean(s).match(/^(\d+\.\d+)/)?.[1] || '';

// 与已译正文术语对齐的章名（仅用于前言未列出章名的教材）
const CHAPTER_ZH = {
  'Essential Ideas': '基本原理', 'Atoms, Molecules, and Ions': '原子、分子与离子',
  'Composition of Substances and Solutions': '物质与溶液的组成', 'Stoichiometry of Chemical Reactions': '化学反应的化学计量',
  'Thermochemistry': '热化学', 'Electronic Structure and Periodic Properties of Elements': '元素的电子结构与周期性质',
  'Chemical Bonding and Molecular Geometry': '化学键与分子几何', 'Advanced Theories of Covalent Bonding': '共价键进阶理论',
  'Gases': '气体', 'Liquids and Solids': '液体与固体', 'Solutions and Colloids': '溶液与胶体', 'Kinetics': '化学动力学',
  'Fundamental Equilibrium Concepts': '化学平衡基础', 'Acid-Base Equilibria': '酸碱平衡',
  'Equilibria of Other Reaction Classes': '其他反应类型的平衡', 'Thermodynamics': '热力学', 'Electrochemistry': '电化学',
  'Representative Metals, Metalloids, and Nonmetals': '主族金属、类金属与非金属',
  'Transition Metals and Coordination Chemistry': '过渡金属与配位化学', 'Organic Chemistry': '有机化学', 'Nuclear Chemistry': '核化学',
  'The Study of Life': '生命的研究', 'The Chemical Foundation of Life': '生命的化学基础', 'Biological Macromolecules': '生物大分子',
  'Cell Structure': '细胞结构', 'Structure and Function of Plasma Membranes': '质膜的结构与功能', 'Metabolism': '代谢',
  'Cellular Respiration': '细胞呼吸', 'Photosynthesis': '光合作用', 'Cell Communication': '细胞通讯', 'Cell Reproduction': '细胞增殖',
  "Mendel's Experiments and Heredity": '孟德尔的实验与遗传', 'Modern Understandings of Inheritance': '现代遗传学认识',
  'DNA Structure and Function': 'DNA 的结构与功能', 'Genes and Proteins': '基因与蛋白质', 'Gene Expression': '基因表达',
  'Biotechnology and Genomics': '生物技术与基因组学', 'Evolution and the Origin of Species': '进化与物种起源',
  'The Evolution of Populations': '种群的进化', 'Phylogenies and the History of Life': '系统发育与生命史', 'Viruses': '病毒',
  'Prokaryotes: Bacteria and Archaea': '原核生物：细菌与古菌', 'Protists': '原生生物', 'Fungi': '真菌',
  'Seedless Plants': '无种子植物', 'Seed Plants': '种子植物', 'Introduction to Animal Diversity': '动物多样性导论',
  'Invertebrates': '无脊椎动物', 'Vertebrates': '脊椎动物', 'Plant Form and Physiology': '植物形态与生理',
  'Soil and Plant Nutrition': '土壤与植物营养', 'Plant Reproduction': '植物繁殖',
  'The Animal Body: Basic Form and Function': '动物身体：基本形态与功能', 'Animal Nutrition and the Digestive System': '动物营养与消化系统',
  'The Nervous System': '神经系统', 'Sensory Systems': '感觉系统', 'The Endocrine System': '内分泌系统',
  'The Musculoskeletal System': '肌肉骨骼系统', 'The Respiratory System': '呼吸系统', 'The Circulatory System': '循环系统',
  'Osmotic Regulation and Excretion': '渗透调节与排泄', 'The Immune System': '免疫系统',
  'Animal Reproduction and Development': '动物繁殖与发育', 'Ecology and the Biosphere': '生态学与生物圈',
  'Population and Community Ecology': '种群与群落生态学', 'Ecosystems': '生态系统',
  'Conservation Biology and Biodiversity': '保护生物学与生物多样性',
  'Introduction to Biology': '生物学导论', 'Chemistry of Life': '生命的化学', 'Cell Structure and Function': '细胞结构与功能',
  'How Cells Obtain Energy': '细胞如何获取能量', 'Reproduction at the Cellular Level': '细胞水平的繁殖',
  'The Cellular Basis of Inheritance': '遗传的细胞基础', 'Patterns of Inheritance': '遗传规律', 'Molecular Biology': '分子生物学',
  'Biotechnology': '生物技术', 'Evolution and Its Processes': '进化及其过程', 'Diversity of Life': '生命多样性',
  'Diversity of Microbes, Fungi, and Protists': '微生物、真菌与原生生物的多样性', 'Diversity of Plants': '植物多样性',
  'Diversity of Animals': '动物多样性', "The Body's Systems": '人体系统', 'The Immune System and Disease': '免疫系统与疾病',
  'Ecosystems and the Biosphere': '生态系统与生物圈', 'Conservation and Biodiversity': '保护与生物多样性',
  'Meiosis and Sexual Reproduction': '减数分裂与有性生殖'
};

function build(book) {
  const toc = readJson(`data/books/${book}/toc.json`);
  const pages = toc.pages || [];
  const chapters = toc.chapters || [];
  const pageTitleZh = {};
  const chapterTitleZh = {};
  const unitTitleZh = {};
  const chapterList = [];
  const cache = new Map();
  const tr = (slug) => {
    if (!cache.has(slug)) cache.set(slug, safeRead(trFile(book, slug)));
    return cache.get(slug);
  };
  const enPage = (slug) => safeRead(`data/books/${book}/pages/${slug}.json`);

  // 1) 页面标题：译文 title-<slug> 块 os-text -> title_zh（去章前缀）
  for (const p of pages) {
    const t = tr(p.slug);
    if (!t) continue;
    const m = (t.blocks?.[`title-${p.slug}`] || '').match(/<span class="os-text">([\s\S]*?)<\/span>/);
    let title = m ? clean(m[1]) : clean(t.title_zh).replace(/^第\s*\d+\s*章\s*/, '').trim();
    // 清理译文标题中残留的章号前缀（如「4 章 导言」「第 1 章 视觉联系题」）
    title = title.replace(/^第?\s*\d+\s*章\s*/, '').trim();
    if (!title) title = clean(t.title_zh).replace(/^第\s*\d+\s*章\s*/, '').trim();
    if (title) pageTitleZh[p.slug] = title;
    else if (/^chapter-\d+$/.test(p.slug)) {
      const num = p.slug.split('-')[1];
      const zh = chapterTitleZh[num] || CHAPTER_ZH[p.chapter_title?.replace(/^\d+\s+/, '')] || '';
      if (zh) pageTitleZh[p.slug] = `${num} · ${zh}`;
    }
  }

  // 2) 前言目录：中英 <li> 对齐 -> 章/单元上下文映射
  const enPreface = enPage('preface');
  const zhPreface = tr('preface');
  const pairs = [];
  if (enPreface && zhPreface) {
    for (const b of enPreface.blocks || []) {
      const zhHtml = zhPreface.blocks?.[b.id];
      if (!zhHtml) continue;
      const es = lis(b.en);
      const zs = lis(zhHtml);
      if (!es.length || es.length !== zs.length) continue;
      for (let i = 0; i < es.length; i++) {
        const en = es[i].replace(/^(?:Chapter|Unit)\s*\d+\s*[:：]?\s*/i, '').replace(/[。.]$/, '').trim();
        const zh = zs[i].replace(/[。.]$/, '').trim();
        if (en && zh) pairs.push([norm(en), zh]);
      }
    }
  }

  const units = [...new Set(pages.map((p) => p.unit).filter(Boolean))];
  const unitPairs = pairs.filter(([, raw]) => /^(?:第\s*\d+\s*单元|单元\s*\d+)/.test(raw));
  units.forEach((en, i) => {
    const k = norm(en);
    const hit = unitPairs.find(([e]) => e === k || e.startsWith(k) || k.startsWith(e)) || unitPairs[i];
    if (hit) unitTitleZh[en] = hit[1].replace(/^(?:第\s*\d+\s*单元|单元\s*\d+)\s*[:：]?\s*/, '').split('。')[0].trim();
  });

  // 3) 章导言「本章大纲」按节号/位置与 TOC 对齐 -> 节中文标题
  for (const c of chapters) {
    const intro = pages.find((p) => p.chapter === c.number && /-introduction$/.test(p.slug));
    const secs = pages.filter((p) => p.chapter === c.number && /^\d+\.\d+\s/.test(clean(p.title)));
    if (intro && secs.length) {
      const enP = enPage(intro.slug);
      const zhP = tr(intro.slug);
      const getList = (blocks, pick) => {
        for (const k of ['blk-00003', 'blk-00002']) {
          const html = pick(blocks, k);
          if (html && /<li/.test(html) && lis(html).length) return lis(html);
        }
        return [];
      };
      const es = getList(enP?.blocks || [], (b, k) => b[k]?.en || b.find?.((x) => x.id === k)?.en);
      const zs = getList(zhP?.blocks || {}, (b, k) => b?.[k] || '');
      const nums = secs.map((s) => secNum(s.title));
      if (es.length === secs.length && zs.length === secs.length
        && es.map(secNum).join('|') === nums.join('|')) {
        for (let i = 0; i < secs.length; i++) {
          const zh = stripNum(zs[i]);
          if (zh) pageTitleZh[secs[i].slug] = zh;
        }
      }
    }
  }

  // 4) 章标题：前言章节列表精确匹配 -> 首节译文标题章前缀 -> 术语表
  const chapterPairs = pairs.filter(([, raw]) => /^第\s*\d+\s*章/.test(raw));
  for (const c of chapters) {
    const ck = norm(clean(c.title).replace(/^\d+\s+/, ''));
    let zh = chapterPairs.find(([e]) => e === ck || ck.startsWith(e) || e.startsWith(ck))?.[1] || '';
    zh = zh.replace(/^第\s*\d+\s*章\s*[:：]?\s*/, '').split('。')[0].trim();
    if (!zh) {
      const first = pages.find((p) => p.chapter === c.number && /^\d+\.\d+\s/.test(clean(p.title)));
      const m = first && (tr(first.slug)?.title_zh || '').match(/^第\s*\d+\s*章\s*(.+?)\s+第?\s*\d+\.\d+/);
      if (m?.[1]) zh = m[1].trim();
    }
    if (!zh) zh = CHAPTER_ZH[clean(c.title).replace(/’/g, "'")] || CHAPTER_ZH[clean(c.title)] || '';
    if (zh) chapterTitleZh[c.number] = zh;
    chapterList.push({ number: c.number, slug: c.slug, en: clean(c.title), zh });
    // 章节页（toc.chapters 的 slug 不在 toc.pages 中）：补章节中文名，避免导航显示英文/undefined
    if (c.slug && !pageTitleZh[c.slug] && zh) pageTitleZh[c.slug] = zh;
  }

  // 清理无效译文键，避免目录出现 undefined
  for (const [k, v] of Object.entries(pageTitleZh)) {
    if (!v || /undefined|null|nan/i.test(String(v))) delete pageTitleZh[k];
  }

  return {
    title_zh: zhPreface?.title_zh || toc.title_zh || toc.title,
    pages: pageTitleZh,
    chapters: chapterTitleZh,
    units: unitTitleZh,
    chapterList
  };
}

const out = { version: 1, generated_from: 'data/translations', books: {} };
for (const book of P0) {
  const info = build(book);
  out.books[book] = info;
  console.log(book, 'pages', Object.keys(info.pages).length,
    'chapters', Object.values(info.chapters).filter(Boolean).length, '/', info.chapterList.length,
    'units', Object.keys(info.units).length);
}
fs.writeFileSync('data/i18n/nav.zh.json', JSON.stringify(out, null, 1) + '\n');
