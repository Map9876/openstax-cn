import sys
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
slug='13-summary'
d=load_page(slug)
zh={
 'title-13-summary':'<h2 data-type="document-title"><span class="os-number">13</span> <span class="os-text">小结</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">小结</span></h2>',
 'fs-idp165520928':'<p id="fs-idp165520928">反应混合物的组成可用一个称为<em data-effect="italics">反应商</em> <em data-effect="italics">Q</em> 的数学函数表示。对于处于平衡的反应，组成保持不变，此时的 <em data-effect="italics">Q</em> 称为<em data-effect="italics">平衡常数</em> <em data-effect="italics">K</em>。</p>',
}
save(slug,'小结',zh)
