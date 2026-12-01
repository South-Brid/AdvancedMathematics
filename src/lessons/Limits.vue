<script setup>
import { ref } from 'vue'
const band = ref(4)
</script>

<template>
<article class="lesson-body">
<section id="concept">
<h2>概念</h2>
<p>数列把每个正整数 n 对应到一项 aₙ。图上横轴是项号，纵轴是这一项的值。说“极限是 A”，说的是向右走时，这些点的<b>高度</b>趋向 A。</p>
<p>怎样把“越来越近”说准确？在高度 A 的上下各留一点误差，画出一条水平带。只要这条带有宽度，哪怕画得再窄，最终也要能找到一项，从它往后所有点都留在带内。早期有几项离得远，或者点从上下两侧交替进入，都允许。</p>
</section>
<section id="definitions">
<h2>定义</h2>
<p class="definition"><b>定义</b>　对任意 ε &gt; 0，都存在正整数 N，使得对<b>所有</b> n &gt; N，都有 |aₙ − A| &lt; ε。记作 <span class="formula">lim<sub>n→∞</sub> aₙ = A</span>。</p>
<p>ε 由你任意指定；N 可以随 ε 改变，只要足够大。带外允许有有限多项。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2544">42:24 定义的几何意义</a></p>
<p><b>符号怎么读？</b> ε 指定纵轴上的距离，N 是横轴上的项号门槛。|aₙ−A| &lt; ε 等价于 A−ε &lt; aₙ &lt; A+ε。先给任意 ε，再找一个能管住整个尾部的 N；若存在某个 ε，无论 N 多大后面总有点落在带外，数列就不趋于这个 A。</p>
<details><summary>有界、单调、子列分别是什么意思？</summary><p><b>有界</b>：存在固定的 M &gt; 0，对每一项都有 |aₙ| ≤ M。<b>单调不减</b>：每项都不小于前一项；单调不增则相反。<b>子列</b>：按原来的先后次序挑出无穷多项，例如所有偶数项。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=364">06:04 板书</a></p></details>
</section>
<section id="examples">
<h2>课堂案例</h2>
<div class="case" id="sequence">
<h3>先读图 · ½、⅔、¾ 的高度靠近哪里？</h3>
<div class="pair"><figure class="board"><img data-plot="fraction" src="../assets/plots/fraction.svg" alt="横轴为正整数 n，纵轴为第 n 项。n/(n+1) 的散点从下方趋近水平线 y=1。"><figcaption>例 1 的数列：横坐标一路增大，纵坐标越来越接近 1。</figcaption></figure>
<div><p>把每个正整数 n 对应到一个数 aₙ，就得到数列。图上每个点是 <b>(n, aₙ)</b>。看极限时，沿横轴向右走，读的是点的<b>高度</b>。</p>
<p class="formula">aₙ = n/(n+1)：½，⅔，¾，…</p><p>每项都小于 1；极限仍然可以等于 1。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1546">25:46 板书</a></p>
</div></div>
</div>
<div class="case" id="epsilon">
<h3>验证定义 · 改变 ε，哪一项以后都进带？</h3>
<p>老师画的是 <span class="formula">aₙ = 1 + (−1)<sup>n+1</sup>/n</span>。前五项是 2、1/2、4/3、3/4、6/5，分别落在 1 的上下两侧。它们到 1 的距离都是 <b>1/n</b>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1187">19:47 课堂图</a></p>
<figure class="board">
<fieldset><legend>选一个容许误差 ε</legend><label><input type="radio" name="band" v-model="band" :value="2"> 1/2</label><label><input type="radio" name="band" v-model="band" :value="4"> 1/4</label><label><input type="radio" name="band" v-model="band" :value="10"> 1/10</label></fieldset>
<img v-show="band === 2" data-plot="band2" src="../assets/plots/band2.svg" alt="误差为二分之一，第 2 项恰在边界，从第 3 项起都在带内。">
<img v-show="band === 4" data-plot="band4" src="../assets/plots/band4.svg" alt="误差为四分之一，第 4 项恰在边界，从第 5 项起都在带内。">
<img v-show="band === 10" data-plot="band10" src="../assets/plots/band10.svg" alt="误差为十分之一，第 10 项恰在边界，从第 11 项起都在带内。">
<figcaption><output id="band-readout" aria-live="polite">ε = 1/{{ band }}，取 N = {{ band }}。从第 {{ band + 1 }} 项起，每一点都严格落在带内。</output>空心点表示尚未满足误差要求，实心点表示满足。第 N 项恰在边界上。</figcaption></figure>
</div>
<div class="case" id="proof">
<h3>例 1 · 用定义证明 n/(n+1) → 1</h3>
<ol><li><b>算距离。</b> 对 n ≥ 1，<span class="formula">|n/(n+1) − 1| = 1/(n+1)</span>。</li>
<li><b>倒推项号。</b> 要让距离小于 ε，解出 <span class="formula">1/(n+1) &lt; ε ⇔ n &gt; 1/ε − 1</span>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1814">30:14 板书</a></li>
<li><b>正向写证明。</b> 任给 ε &gt; 0，取 <span class="formula">N = ⌈1/ε⌉</span>（向上取整）。当 n &gt; N 时，n+1 &gt; 1/ε，所以 |aₙ−1| &lt; ε。由定义，极限为 1。</li></ol>
<details><summary>老师用向下取整，为什么两种取法都可以？</summary><p>板书从 1/ε−1 出发，取 ⌊1/ε−1⌋+1。若要求 N 为正整数，可再与 1 取较大者。N 够大就行，也可以选得更大。例如 ε = 0.01，第 99 项误差恰为 0.01，从第 100 项起已经合格，取 N = 100 也能完成证明。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1997">33:17 板书</a></p></details>
<h4>例 2、例 3 · 同一种证明怎样换底数？</h4>
<table><thead><tr><th>要证的极限</th><th>怎样让误差小于 ε</th></tr></thead><tbody>
<tr><th>2<sup>−n</sup> → 0</th><td>2<sup>−n</sup> &lt; ε ⇔ 2<sup>n</sup> &gt; 1/ε ⇔ n &gt; log₂(1/ε)。取大于这个数的正整数 N 即可。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2173">36:13 例 2</a></td></tr>
<tr><th>q<sup>n</sup> → 0<br>（|q| &lt; 1）</th><td>q = 0 时每项都是 0。若 0 &lt; |q| &lt; 1，误差是 |q|<sup>n</sup>。取对数得到 n ln|q| &lt; ln ε；因为 ln|q| &lt; 0，除法要反向，故取正整数 N &gt; ln ε / ln|q|。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2373">39:33 例 3</a></td></tr>
</tbody></table>
</div>
<div class="case" id="properties">
<h3>把定义用到证明里 · 极限为何唯一？</h3>
<table><thead><tr><th>性质</th><th>结论与理由</th></tr></thead><tbody>
<tr><th>唯一性</th><td>假设极限既是 A 又是 B，且 A &lt; B。取 ε = (B−A)/2。A 的开邻域和 B 的开邻域在中点处都不含端点。越过两个门槛中较大的那个，同一项必须既小于又大于中点，矛盾。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3046">50:46 证明</a></td></tr>
<tr><th>有界性</th><td>取 ε = 1，尾部满足 |aₙ| &lt; |A|+1。再把前 N 项的绝对值和 |A|+1 一起取最大值，就管住了整个数列。反过来，有界数列也可能发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3314">55:14 证明</a></td></tr>
<tr><th>保号性</th><td>若 A &gt; 0，取 ε = A/2，后面各项就都大于 A/2 &gt; 0。A &lt; 0 的情形类似。反过来，各项都为正，极限可能为 0，例如 1/n。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3644">60:44 板书</a></td></tr>
<tr><th>保不等式性</th><td>两数列都收敛，且从某项起 aₙ ≤ bₙ，则 A ≤ B。即使每项严格小于，极限也可能相等。若已知 A &lt; B，则从某项起有 aₙ &lt; bₙ。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3827">63:47 推论</a></td></tr>
</tbody></table>
</div>
<div class="case" id="subsequence">
<h3>例 5 · 用子列证明交替数列发散</h3>
<div class="pair"><figure class="board"><img data-plot="alternate" src="../assets/plots/alternate.svg" alt="奇数项全在高度 1，偶数项全在高度负 1，二者距离始终为 2。"><figcaption>点始终分成上下两排，两排之间的距离一直是 2。</figcaption></figure>
<div><p><b>取两条子列。</b> aₙ = (−1)<sup>n+1</sup> 的奇数项全是 1，偶数项全是 −1。若原数列收敛，任一子列都得趋于同一极限。这里分别趋于 1 和 −1，故原数列发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2595">43:15 例 5</a> · <a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3918">65:18 子列判别</a></p>
<p><b>对照开头的误差带：</b>两列都上下跳动。一列的摆幅 1/n 越来越小；另一列的摆幅始终是 1。</p></div></div>
<details><summary>只看奇、偶子列，什么时候够用？</summary>
<p>若奇数项和偶数项都趋于 A，就覆盖了原数列的全部项，原数列也趋于 A。课堂序列 0，1/2，0，1/4，0，1/8，… 的两条子列都趋于 0。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4198">69:58 板书</a></p>
<p>再看 sin(nπ/2)：它循环取 1，0，−1，0。分别取第 4k+1 项和第 4k+2 项（k ≥ 0），得到常数列 1 和 0，已经足够判定发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4055">67:35 板书</a></p></details>
</div>
<div class="case" id="review">
<h3>对照课末板书判断收敛或发散</h3>
<table><thead><tr><th>结果</th><th>数列</th><th>看哪里</th></tr></thead><tbody>
<tr><th>趋于 0</th><td>1/n，3<sup>−n</sup>，e<sup>−n</sup>，(−1/2)<sup>n</sup></td><td>看绝对值有没有缩小到 0。</td></tr>
<tr><th>趋于 1</th><td>常数列 1，n/(n+1)</td><td>一列始终在 1 上，另一列从下方靠近。</td></tr>
<tr><th>趋于 +∞</th><td>n，3<sup>n</sup>，e<sup>n</sup></td><td>最终超过任意指定的高度，没有有限极限。</td></tr>
<tr><th>振荡发散</th><td>(−3)<sup>n</sup></td><td>绝对值越变越大，符号仍交替；奇、偶两列往相反方向走。</td></tr>
</tbody></table><p><a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4500">75:00 回看课末板书</a></p>
</div>
</section>
<section id="programming">
<h2>程序应用</h2>
<h3>累计探活成功率何时超过 99%？</h3>
<p>第一次探活失败，之后每次都成功。再成功 n 次，累计成功率就是课堂上的 <b>n/(n+1)</b>。成功 99 次时是 99/100，刚好 99%；成功 100 次时是 100/101，约 99.01%，首次超过门槛。</p>
<p class="formula">离 100% 的差距 = 1/(n+1)。取 ε = 0.01、N = 99，只要 n &gt; N，差距就小于 1 个百分点。</p>
<details><summary>看 Python 怎样精确判断告警门槛</summary>
<pre class="example-code"><code>def above_99_percent(successes):
    total = successes + 1  # 累计一次失败
    return 100 * successes &gt; 99 * total

assert not above_99_percent(99)
assert above_99_percent(100)</code></pre>
<p>代码用整数交叉相乘比较，省去百分比四舍五入。如果仪表盘只统计最近 100 次，第 101 次探活时失败记录已滑出窗口，此时窗口成功率就等于 100%。</p></details>
</section>
</article>
</template>

<style scoped>
h1,h2,h3{font-family:"STIX Two Text","SimSun",serif;line-height:1.3}h2{font-size:26px;margin:0 0 10px}h3{font-size:19px;margin:12px 0 5px}p,figure{margin:6px 0}a,summary{color:var(--accent)}a{text-underline-offset:3px}summary,label{cursor:pointer}
section{padding:23px 0;border-bottom:1px solid var(--line);scroll-margin-top:12px}
header p,footer,.source{font-size:14px;color:var(--muted)}.source{white-space:nowrap;color:var(--accent)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:15px}.board{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:12px 16px}
img[hidden]{display:none}img{display:block;width:100%;height:auto}figcaption{font-size:15px}
.formula{font:1.15em/1.7 "Cambria Math","Microsoft YaHei",serif}.definition{border-left:3px solid var(--accent);padding:8px 14px;background:var(--panel);margin:10px 0}
fieldset{border:0;margin:0;padding:0}legend{font-weight:600}fieldset label{display:inline-block;padding:3px 12px 3px 0}input{accent-color:var(--accent)}output{display:block;color:var(--ink);font-weight:600}
table{width:100%;border-collapse:collapse;font-size:15px}th,td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:9px 10px}thead th{background:var(--panel)}td:first-child,th:first-child{width:20%}
details{margin-top:10px}details p{padding-left:12px}ol{padding-left:1.6em;margin:8px 0}li{margin:6px 0}
@media(max-width:680px){.pair{grid-template-columns:1fr}.board{padding:9px}.formula{font-size:1.04em}table{font-size:14px}th,td{padding:7px 5px}}
.example-code{background:#f4efe6;border:1px solid #d6c8b8;border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.6 Consolas,monospace}
</style>
