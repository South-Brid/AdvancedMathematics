<script setup>
import { ref } from 'vue'
const band = ref(4)
</script>

<template>
<article class="lesson-body">
<section id="sequence">
<h2>数列、通项和子列</h2>
<p>把正整数 n 按次序送入同一条规则，得到的第 n 项记作 aₙ。比较 <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，<math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>，<math><mfrac><mn>1</mn><mn>8</mn></mfrac></math>，… 和 <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，<math><mfrac><mn>2</mn><mn>3</mn></mfrac></math>，<math><mfrac><mn>3</mn><mn>4</mn></mfrac></math>，…：第一列的通项是 <math><mfrac><mn>1</mn><msup><mn>2</mn><mi>n</mi></msup></mfrac></math>，第二列是 <math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>。写下通项，才能讨论后面任意一项。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=136">02:16 板书</a></p>
<p><b>有界</b>：存在固定的 M &gt; 0，对每一项都有 |aₙ| ≤ M。<b>单调不减</b>：每项都不小于前一项；单调不增则相反。<b>子列</b>：按原来的先后次序挑出无穷多项，例如所有偶数项。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=364">06:04 板书</a></p>
</section>

<section id="epsilon">
<h2>收敛的直观与 ε–N 定义</h2>
<p>常数列 1 的各项都在高度 1；数列 <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math> 一直下降并靠近 0；数列 n 一直增大，没有有限极限。数列也可以在目标高度的两侧交替取值，只要到这个高度的距离趋于 0。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=674">11:14 板书</a></p>
<p class="definition"><b>定义</b>　对任意 ε &gt; 0，都存在正整数 N，使得对<b>所有</b> n &gt; N，都有 |aₙ − A| &lt; ε。记作 <span class="formula">lim<sub>n→∞</sub> aₙ = A</span>。</p><a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=765">12:45 板书</a>
<p><b>符号怎么读？</b> ε 指定纵轴上的距离，N 是横轴上的项号门槛。|aₙ−A| &lt; ε 等价于 A−ε &lt; aₙ &lt; A+ε。先给任意 ε，再找一个能管住整个尾部的 N；若存在某个 ε &gt; 0，无论 N 多大后面总有点落在带外，数列就不趋于这个 A。</p>
<p>以数列 <span class="formula">aₙ = 1 + <math><mfrac><msup><mrow><mo>(</mo><mo>−</mo><mn>1</mn><mo>)</mo></mrow><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></msup><mi>n</mi></mfrac></math></span> 为例。前五项是 2、<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>、<math><mfrac><mn>4</mn><mn>3</mn></mfrac></math>、<math><mfrac><mn>3</mn><mn>4</mn></mfrac></math>、<math><mfrac><mn>6</mn><mn>5</mn></mfrac></math>，分别落在 1 的上下两侧。它们到 1 的距离都是 <b><math><mfrac><mn>1</mn><mi>n</mi></mfrac></math></b>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1187">19:47 课堂图</a></p>
<figure class="board">
<fieldset><legend>选一个容许误差 ε</legend><label><input type="radio" name="band" v-model="band" :value="2"> <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math></label><label><input type="radio" name="band" v-model="band" :value="4"> <math><mfrac><mn>1</mn><mn>4</mn></mfrac></math></label><label><input type="radio" name="band" v-model="band" :value="10"> <math><mfrac><mn>1</mn><mn>10</mn></mfrac></math></label></fieldset>
<img v-show="band === 2" data-plot="band2" src="../assets/plots/band2.svg" alt="误差为二分之一，第 2 项恰在边界，从第 3 项起都在带内。">
<img v-show="band === 4" data-plot="band4" src="../assets/plots/band4.svg" alt="误差为四分之一，第 4 项恰在边界，从第 5 项起都在带内。">
<img v-show="band === 10" data-plot="band10" src="../assets/plots/band10.svg" alt="误差为十分之一，第 10 项恰在边界，从第 11 项起都在带内。">
<figcaption><output id="band-readout" aria-live="polite">ε = <math><mfrac><mn>1</mn><mn>{{ band }}</mn></mfrac></math>，取 N = {{ band }}。从第 {{ band + 1 }} 项起，每一点都严格落在带内。</output>空心点表示尚未满足误差要求，实心点表示满足。第 N 项恰在边界上。</figcaption></figure>
<p>再看 aₙ = <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math>。令 ε = <math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>，第 4 项恰在边缘，从第 5 项起才有 |aₙ−0| &lt; <math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>，因此可以选 N = 4。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1455">24:15 板书</a></p>
</section>

<section id="proof">
<h2>例 1–3 · 用定义证明极限</h2>
<div class="pair"><figure class="board"><img data-plot="fraction" src="../assets/plots/fraction.svg" alt="横轴为正整数 n，纵轴为第 n 项。n/(n+1) 的散点从下方趋近水平线 y=1。"><figcaption>例 1 的数列：横坐标一路增大，纵坐标越来越接近 1。</figcaption></figure>
<div><p>把每个正整数 n 对应到一个数 aₙ，就得到数列。图上每个点是 <b>(n, aₙ)</b>。看极限时，沿横轴向右走，读的是点的<b>高度</b>。</p>
<p class="formula">aₙ = <math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>：<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，<math><mfrac><mn>2</mn><mn>3</mn></mfrac></math>，<math><mfrac><mn>3</mn><mn>4</mn></mfrac></math>，…</p><p>每项都小于 1；极限仍然可以等于 1。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1546">25:46 板书</a></p>
</div></div>
<h3>例 1　证明 <math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math> → 1</h3>
<ol><li><b>算距离。</b> 对 n ≥ 1，<span class="formula">|<math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math> − 1| = <math><mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math></span>。</li>
<li><b>倒推项号。</b> 要让距离小于 ε，解出 <span class="formula"><math><mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math> &lt; ε ⇔ n &gt; <math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math> − 1</span>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1814">30:14 板书</a></li>
<li><b>正向写证明。</b> 任给 ε &gt; 0，从刚解出的门槛往上取一个整数。取 <span class="formula">N = max{1, ⌊<math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math>−1⌋+1}</span>，其中 ⌊·⌋ 表示向下取整。这样 N &gt; <math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math>−1。只要 n &gt; N，就有 n+1 &gt; <math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math>，所以 |aₙ−1| &lt; ε。由定义，极限为 1。</li></ol>
<details><summary>为什么不必找最小的 N？</summary><p>把 N 取大，只会略去更多开头的项，后面的保证依然成立。例如 ε = 0.01，第 99 项误差恰为 0.01，从第 100 项起已经合格，取 N = 100 也能完成证明。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=1997">33:17 板书</a></p></details>
<h4>例 2、例 3 · 同一种证明怎样换底数？</h4>
<table><thead><tr><th>要证的极限</th><th>怎样让误差小于 ε</th></tr></thead><tbody>
<tr><th>2<sup>−n</sup> → 0</th><td>2<sup>−n</sup> &lt; ε ⇔ 2<sup>n</sup> &gt; <math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math> ⇔ n &gt; log₂(<math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math>)。取大于这个数的正整数 N 即可。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2173">36:13 例 2</a></td></tr>
<tr><th>q<sup>n</sup> → 0<br>（|q| &lt; 1）</th><td>q = 0 时每项都是 0。若 0 &lt; |q| &lt; 1，误差是 |q|<sup>n</sup>。取对数得到 n ln|q| &lt; ln ε；因为 ln|q| &lt; 0，除法要反向，故取正整数 N &gt; <math><mfrac><mrow><mi>ln</mi><mi>ε</mi></mrow><mrow><mi>ln</mi><mo>|</mo><mi>q</mi><mo>|</mo></mrow></mfrac></math>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2373">39:33 例 3</a></td></tr>
</tbody></table>
<p>ε 由你任意指定；N 可以随 ε 改变，只要足够大。带外允许有有限多项。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2544">42:24 定义的几何意义</a></p>
<figure class="example-plot"><img src="../assets/plots/geometric-sequences.svg" alt="2 的负 n 次方为正，负二分之一的 n 次方在正负之间交替；两者到零的距离相同。"><figcaption>圆点是 2⁻ⁿ，叉号是 (−<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>)ⁿ。偶数项重合，奇数项高度互为相反数；每向右一步，两列到 0 的距离都减半。</figcaption></figure>
</section>

<section id="divergence">
<h2>例 5 · 交替数列为什么发散？</h2>
<p>写出 aₙ = (−1)<sup>n+1</sup> 的各项：1，−1，1，−1，…。若把 1 当候选极限，任取多大的 N，后面仍有 −1；换成 −1，也同样会遇到 1。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=2595">43:15 板书</a></p>
<figure class="board"><img data-plot="alternate" src="../assets/plots/alternate.svg" alt="奇数项全在高度 1，偶数项全在高度负 1，二者距离始终为 2。"><figcaption>点始终分成上下两排，两排之间的距离一直是 2。</figcaption></figure>
<p>能否靠近另一个 A？取 ε = <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，误差带的全宽只有 1，而 1 与 −1 相距 2。无论带子放在哪里，总有一排点落在外面，且这排点会无穷多次出现。</p>
</section>

<section id="properties">
<h2>收敛数列的性质：定理 1–4</h2>
<div class="theorem">
<h3>唯一性</h3>
<p>若数列收敛，它的极限唯一。若 aₙ → A 且 aₙ → B，则 A = B。</p>
</div>
<p>假设极限既是 A 又是 B，且 A &lt; B。取 ε = <math><mfrac><mrow><mi>B</mi><mo>−</mo><mi>A</mi></mrow><mn>2</mn></mfrac></math>。A 的开邻域和 B 的开邻域在中点处都不含端点。越过两个门槛中较大的那个，同一项必须既小于又大于中点，矛盾。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3046">50:46 证明</a></p>
<div class="theorem">
<h3>有界性</h3>
<p>若 aₙ 收敛到有限的 A，则存在 M &gt; 0，使每一项都满足 |aₙ| ≤ M。</p>
</div>
<p>取 ε = 1，尾部满足 |aₙ| &lt; |A|+1。再把前 N 项的绝对值和 |A|+1 一起取最大值，就管住了整个数列。因此，发现数列无界就能判定它发散。反过来，(−1)ⁿ 有界却发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3314">55:14 证明</a></p>
<div class="theorem">
<h3>保号性</h3>
<p>若 aₙ → A 且 A &gt; 0，则从某一项起 aₙ &gt; 0；若 A &lt; 0，则从某一项起 aₙ &lt; 0。</p>
</div>
<p>若 A &gt; 0，取 ε = <math><mfrac><mi>A</mi><mn>2</mn></mfrac></math>，后面各项就都大于 <math><mfrac><mi>A</mi><mn>2</mn></mfrac></math> &gt; 0。A &lt; 0 的情形类似。反过来，各项都为正，极限可能为 0，例如 <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math>。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3644">60:44 板书</a></p>
<div class="theorem">
<h3>保不等式性</h3>
<p>若 aₙ → A、bₙ → B，且从某一项起 aₙ ≤ bₙ，则 A ≤ B。</p>
</div>
<p>即使每项严格小于，极限也可能相等。若已知 A &lt; B，则从某项起有 aₙ &lt; bₙ。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3827">63:47 推论</a></p>
</section>

<section id="subsequence">
<h2>子列与原数列：定理 5–6</h2>
<div class="theorem">
<h3>定理 · 收敛数列的子列</h3>
<p>若 aₙ → A，则按原顺序抽出的每一条无限子列也趋于 A。</p>
</div>
<p>子列保持原顺序，抽取到足够后面，就都属于同一个误差带。回看例 5：奇数项全为 1，偶数项全为 −1，两条子列的极限不同，于是原数列发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=3918">65:18 板书</a></p>
<p>再看 sin(<math><mfrac><mrow><mi>n</mi><mi>π</mi></mrow><mn>2</mn></mfrac></math>)：它循环取 1，0，−1，0。分别取第 4k+1 项和第 4k+2 项（k ≥ 0），得到常数列 1 和 0，已经足够判定发散。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4055">67:35 板书</a></p>
<div class="theorem">
<h3>定理 · 奇偶子列判别</h3>
<p>aₙ → A，当且仅当奇数项子列和偶数项子列都趋于 A。两个子列合起来覆盖全部项号。</p>
</div>
<p>数列 0，<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，0，<math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>，0，<math><mfrac><mn>1</mn><mn>8</mn></mfrac></math>，… 的两条子列都趋于 0。<a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4198">69:58 板书</a></p>
<figure class="example-plot"><img src="../assets/plots/odd-even-sequences.svg" alt="奇数项全在高度零，偶数项依次为二分之一、四分之一、六分之一，逐渐靠近零。"><figcaption>把散点按项号拆开看。奇数项已经等于 0，偶数项从上方逼近 0。两组覆盖每一个项号，所以整列也趋于 0。</figcaption></figure>
</section>

<section id="review">
<h2>课末板书练习</h2>
<table><thead><tr><th>结果</th><th>数列</th><th>看哪里</th></tr></thead><tbody>
<tr><th>趋于 0</th><td><math><mfrac><mn>1</mn><mi>n</mi></mfrac></math>，3<sup>−n</sup>，e<sup>−n</sup>，(−<math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>)<sup>n</sup></td><td>看绝对值有没有缩小到 0。</td></tr>
<tr><th>趋于 1</th><td>常数列 1，<math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math></td><td>一列始终在 1 上，另一列从下方靠近。</td></tr>
<tr><th>趋于 +∞</th><td>n，3<sup>n</sup>，e<sup>n</sup></td><td>最终超过任意指定的高度，没有有限极限。</td></tr>
<tr><th>振荡发散</th><td>(−3)<sup>n</sup></td><td>绝对值越变越大，符号仍交替；奇、偶两列往相反方向走。</td></tr>
</tbody></table><p><a class="source" href="https://www.bilibili.com/video/BV193JS62EPF/?p=3&amp;t=4500">75:00 回看课末板书</a></p>
</section>

<section id="programming">
<h2>程序应用</h2>
<h3>累计探活成功率何时超过 99%？</h3>
<p>第一次探活失败，之后每次都成功。再成功 n 次，累计成功率就是课堂上的 <b><math><mfrac><mi>n</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math></b>。成功 99 次时是 <math><mfrac><mn>99</mn><mn>100</mn></mfrac></math>，刚好 99%；成功 100 次时是 <math><mfrac><mn>100</mn><mn>101</mn></mfrac></math>，约 99.01%，首次超过门槛。</p>
<p class="formula">离 100% 的差距 = <math><mfrac><mn>1</mn><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></mfrac></math>。取 ε = 0.01、N = 99，只要 n &gt; N，差距就小于 1 个百分点。</p>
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
