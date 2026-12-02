<script setup>
const replay = seconds => 'https://www.bilibili.com/video/BV193JS62EPF/?p=5&t=' + seconds
</script>

<template>
<article class="lesson-body">
  <section id="infinitesimal">
    <h2>无穷小 · 先写明趋近过程</h2>
    <p class="definition"><b>定义 1</b>　在指定的变化过程中，若一个量的极限等于 0，就称它为这个过程中的无穷小。数列也适用：若 n → ∞ 时 aₙ → 0，则 aₙ 是无穷小。<a :href="replay(74)">01:14 定义</a></p>
    <table><thead><tr><th>原例</th><th>看哪个过程</th><th>怎样判断</th></tr></thead><tbody>
      <tr><th>例 1　sin x</th><td>x → 0</td><td>sin x → 0，是无穷小。<a :href="replay(125)">02:05</a></td></tr>
      <tr><th>例 2　<math><mfrac><mn>1</mn><msup><mn>2</mn><mi>n</mi></msup></mfrac></math></th><td>n → ∞</td><td><math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>、<math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>、<math><mfrac><mn>1</mn><mn>8</mn></mfrac></math>、… 每步减半，极限为 0。<a :href="replay(153)">02:33</a></td></tr>
      <tr><th>例 3　aˣ</th><td>x → 0</td><td>对 a &gt; 0，aˣ → 1，因此在这个过程中不满足定义。<a :href="replay(182)">03:02</a></td></tr>
    </tbody></table>
    <p>常量 0.0001 的极限仍是 0.0001。无论把它写多少位小数，它都不会继续靠近 0。常量中只有 0 本身是无穷小。<a :href="replay(239)">03:59 板书</a></p>
  </section>

  <section id="finite-sum">
    <h2>定理 1 · 有限个无穷小的和</h2>
    <div class="theorem"><h3>无穷小的和</h3><p>在同一过程中，若 α → 0 且 β → 0，则 α + β → 0。逐次相加可推广到任意<b>固定的有限项数</b>。<a :href="replay(290)">04:50 定理</a></p></div>
    <p>x → 0 时，x²、x、sin x 分别趋于 0，所以 x² + x + sin x → 0。证明两项的情形，只需让每项的绝对值都小于 <math><mfrac><mi>ε</mi><mn>2</mn></mfrac></math>，就有 |α + β| ≤ |α| + |β| &lt; ε。<a :href="replay(347)">05:47 三项和</a></p>
    <p><b>为什么要固定项数？</b> 把 n 个 <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math> 加起来，和始终是 1。尽管 <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math> 趋于 0，项数也随 n 增长，不能套用定理 1。<a :href="replay(456)">07:36 反例</a></p>
  </section>

  <section id="bounded-product">
    <h2>定理 2 · 有界量乘无穷小</h2>
    <div class="theorem"><h3>有界函数与无穷小的乘积</h3><p>在同一过程中，若 α → 0，且 |g| 最终被某个固定常数 M 所界定，则 αg → 0。因为 |αg| ≤ M|α|，右边可以任意接近 0。<a :href="replay(513)">08:33 定理</a></p></div>
    <p>x → 0 时，cos(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>) 虽然振荡，绝对值却始终 ≤ 1，所以 x cos(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>) → 0。同理，n → ∞ 时，|(<math><mfrac><mn>1</mn><mi>n</mi></mfrac></math>) sin n| ≤ <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math>，因此该乘积也趋于 0。<a :href="replay(598)">09:58 板书</a></p>
    <table><thead><tr><th>推论</th><th>为什么能用定理 2</th></tr></thead><tbody>
      <tr><th>1　常数乘无穷小仍是无穷小</th><td>常数 C 本身有界，|Cα| = |C| · |α|。<a :href="replay(615)">10:15</a></td></tr>
      <tr><th>2　固定有限个无穷小的乘积仍是无穷小</th><td>趋于 0 的量最终有界，两项相乘后仍趋于 0，可以逐项重复。例如 x sin x → 0（x → 0）。<a :href="replay(729)">12:09</a></td></tr>
    </tbody></table>
    <p><b>相除要另算。</b> 分子、分母都趋于 0，只知道它们各自的极限还不能确定商。比如 x → 0 时，<math><mfrac><mrow><mn>5</mn><mi>x</mi></mrow><mrow><mn>2</mn><mi>x</mi></mrow></mfrac></math> → <math><mfrac><mn>5</mn><mn>2</mn></mfrac></math>，而 <math><mfrac><msup><mi>x</mi><mn>2</mn></msup><mi>x</mi></mfrac></math> → 0。这就是“<math><mfrac><mn>0</mn><mn>0</mn></mfrac></math> 型”中的“未定”。<a :href="replay(855)">14:15 对照</a></p>
    <h3>例 4　求 x → 0 时 x sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>) 的极限</h3>
    <p>对于 x ≠ 0，|sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>)| ≤ 1，因此 |x sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>)| ≤ |x|。用定理 2，得到极限 0。<a :href="replay(912)">15:12 例 4</a></p>
    <figure class="example-plot"><img src="../assets/plots/shrinking-oscillation.svg" alt="振荡曲线被夹在上下两条虚线之间，靠近原点时两条边界的距离缩到零。"><figcaption>虚线是 y = ±|x|。越靠近 0，曲线可摆动的高度越小；空心点表示原式在 x = 0 无定义。</figcaption></figure>
  </section>

  <section id="limit-error">
    <h2>定理 3 · 极限值加上无穷小</h2>
    <div class="theorem"><h3>有限极限与无穷小的等价关系</h3><p>在同一过程中，f(x) → A 的充要条件是能写成 f(x) = A + α(x)，其中 α(x) → 0。<a :href="replay(974)">16:14 定理</a></p></div>
    <p>正向用，令 α(x) = f(x) − A，极限定义就保证这个误差趋于 0。反向用，只要认出“常数 + 趋零误差”，就能读出极限。把例 4 用在这里：3 + x sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>) 的误差是 x sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>)，所以 x → 0 时极限为 3。</p>
  </section>

  <section id="infinite">
    <h2>无穷大 · 绝对值和符号分开看</h2>
    <p class="definition"><b>定义 2</b>　设 f 在 x₀ 的某个去心邻域有定义。若任给 M &gt; 0，都存在 δ &gt; 0，使 0 &lt; |x − x₀| &lt; δ 时总有 |f(x)| &gt; M，就称 f 为 x → x₀ 时的无穷大，记作 f(x) → ∞。<a :href="replay(1060)">17:40 定义</a></p>
    <p>例如 x → 0 时，要保证 |<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>| &gt; M，只需取 δ = <math><mfrac><mn>1</mn><mi>M</mi></mfrac></math>。右侧的 <math><mfrac><mn>1</mn><mi>x</mi></mfrac></math> → +∞，左侧的 <math><mfrac><mn>1</mn><mi>x</mi></mfrac></math> → −∞，两侧的绝对值都能超过任意门槛。若最终总有 f(x) &gt; M，记作 +∞；若最终总有 f(x) &lt; −M，记作 −∞。<a :href="replay(1168)">19:28 三种记号</a></p>
    <h3>例 5　<math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math> 在 x → 0 时趋于哪里？</h3>
    <p>取 δ = <math><mfrac><mn>1</mn><msqrt><mi>M</mi></msqrt></mfrac></math>。只要 0 &lt; |x| &lt; δ，就有 <math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math> &gt; M。左右两侧都为正，所以双侧趋于 +∞。换成 x → 2，极限就是 <math><mfrac><mn>1</mn><mn>4</mn></mfrac></math>；判断无穷大同样要指定趋近过程。<a :href="replay(1271)">21:11 例 5</a></p>
    <div class="plot-pair">
      <figure class="example-plot"><img src="../assets/plots/infinite-reciprocal.svg" alt="1/x 在零的左边跌破负 4，右边升过正 4。"><figcaption><math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>，取 M = 4。横坐标进入阴影区且 x ≠ 0 时，两支分别低于 −4 和高于 4。</figcaption></figure>
      <figure class="example-plot"><img src="../assets/plots/infinite-square.svg" alt="1/x² 在零的左右都越过水平虚线 y=4。"><figcaption><math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math>，同样取 M = 4。只要 0 &lt; |x| &lt; <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>，两支都在虚线 y = 4 上方。</figcaption></figure>
    </div>
  </section>

  <section id="infinite-arithmetic">
    <h2>无穷大的乘积、和与未定式</h2>
    <table><thead><tr><th>同一过程中的条件</th><th>结论与板书示例</th></tr></thead><tbody>
      <tr><th>两个因子的绝对值都趋于 ∞</th><td>乘积的绝对值也趋于 ∞。x → 0 时，(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>)(<math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math>) = <math><mfrac><mn>1</mn><msup><mi>x</mi><mn>3</mn></msup></mfrac></math>，其左右两侧符号不同。<a :href="replay(1328)">22:08</a></td></tr>
      <tr><th>无穷大加有界函数</th><td>和仍是无穷大。例如 |<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math> + sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>)| ≥ |<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>| − 1，右边趋于 +∞。<a :href="replay(1385)">23:05</a></td></tr>
    </tbody></table>
    <p>两个正无穷大相加仍趋于 +∞，相减则要看抵消了多少。例如 x → +∞ 时，(x+1)−x = 1，而 2x−x → +∞。同样，仅凭分子、分母都趋于 +∞ 也不能确定商。∞−∞ 和 <math><mfrac><mo>∞</mo><mo>∞</mo></mfrac></math> 表示待分析的极限形式。<a :href="replay(1601)">26:41 运算对照</a></p>
  </section>

  <section id="reciprocals">
    <h2>定理 4 · 倒数连接无穷大与无穷小</h2>
    <div class="theorem"><h3>倒数关系</h3><p>在同一过程中，若 |f| → +∞，则 <math><mfrac><mn>1</mn><mi>f</mi></mfrac></math> → 0。反过来，若 f → 0 且在趋近过程中最终处处非零，则 |<math><mfrac><mn>1</mn><mi>f</mi></mfrac></math>| → +∞。<a :href="replay(1658)">27:38 定理</a></p></div>
    <p>给定 M &gt; 0，只要 0 &lt; |f| &lt; <math><mfrac><mn>1</mn><mi>M</mi></mfrac></math>，就有 |<math><mfrac><mn>1</mn><mi>f</mi></mfrac></math>| &gt; M。这一步同时解释了为什么要先检查分母非零，以及为什么还得另看符号。</p>
    <p>n → ∞ 时 n² → +∞，所以 <math><mfrac><mn>1</mn><msup><mi>n</mi><mn>2</mn></msup></mfrac></math> → 0。x → 0 时，sin x → 0，且在 0 的充分小的去心邻域内非零，所以 |<math><mfrac><mn>1</mn><mrow><mi>sin</mi><mi>x</mi></mrow></mfrac></math>| → +∞；从左趋近时倒数为负，从右趋近时为正。常函数 0 虽是无穷小，却无法取倒数。<a :href="replay(1795)">29:55 板书</a></p>
  </section>

  <section id="programming">
    <h2>程序应用 · 量化误差会消失吗？</h2>
    <p>把数值存到间距为 h = 2⁻ⁿ 的网格上，每次舍入到最近的格点。增大精度 n 时，同一个数可能一次向上舍入、下一次向下舍入，怎样保证存储值仍趋于原值？</p>
    <p>最远只会舍入半格。把带符号误差写成 h · r，就有 |r| ≤ <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>。由<b>定理 2</b>，有界的 r 乘趋于 0 的 h，误差趋于 0。再由<b>定理 3</b>，存储值 = 原值 + 误差，因此存储值趋于原值。</p>
    <details><summary>运行 Python，检查 <math><mfrac><mn>1</mn><mn>3</mn></mfrac></math> 的舍入误差</summary>
      <pre><code>from fractions import Fraction

value = Fraction(1, 3)
for n in (2, 3, 4, 5):
    step = Fraction(1, 2**n)
    stored = round(value / step) * step
    error = stored - value
    assert abs(error) &lt;= step / 2
    print(n, stored, error)</code></pre>
      <p>四次误差依次是 −<math><mfrac><mn>1</mn><mn>12</mn></mfrac></math>、<math><mfrac><mn>1</mn><mn>24</mn></mfrac></math>、−<math><mfrac><mn>1</mn><mn>48</mn></mfrac></math>、<math><mfrac><mn>1</mn><mn>96</mn></mfrac></math>。符号交替，每加一位，误差上界就减半。</p>
    </details>
  </section>
</article>
</template>

<style scoped>
section { padding: 22px 0; border-bottom: 1px solid var(--line); }
h2 { font-size: 25px; line-height: 1.4; margin: 0 0 10px; }
p { margin: 8px 0; }
.definition { padding: 9px 14px; background: var(--panel); }
table { width: 100%; border-collapse: collapse; margin: 12px 0; }
th, td { text-align: left; vertical-align: top; border-bottom: 1px solid var(--line); padding: 8px; }
thead, figure, pre { background: var(--panel); }
figure { margin: 10px 0; border: 1px solid var(--line); border-radius: 6px; overflow: hidden; }
figcaption { padding: 4px 10px 8px; color: var(--muted); font-size: .9em; }
.plot-pair { display: grid; max-width: 590px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); gap: 10px; }
a { font-size: .88em; white-space: nowrap; }
summary { cursor: pointer; color: var(--accent); }
pre { padding: 12px; overflow-x: auto; }
</style>
