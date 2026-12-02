<script setup>
const replay = seconds => 'https://www.bilibili.com/video/BV193JS62EPF/?p=4&t=' + seconds
</script>

<template>
<article class="lesson-body">
  <section id="infinity">
    <h2>从数列到函数 · 无穷远处的极限</h2>
    <p>上一课在横轴上取 1、2、3、…，看数列 <math><mfrac><mn>1</mn><mi>n</mi></mfrac></math> 的高度趋近哪里。把 n 换成实变量 x，就得到函数 <math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>。现在 10 和 11 之间的每一个实数也要算进去。只要 x 足够大，整段曲线都能贴近高度 0。<a :href="replay(96)">01:36 板书</a></p>
    <figure class="example-plot"><img src="../assets/plots/reciprocal-samples.svg" alt="圆点只在正整数处，曲线经过这些点并填满它们之间的横坐标。"><figcaption>从左往右读，点和曲线都靠近横轴。比如 x = 2.5 时，函数还有高度 0.4，数列在这个横坐标上没有项。</figcaption></figure>
<p class="definition"><b>ε–X 定义</b>　写作 lim<sub>x→+∞</sub> f(x) = A。任给误差 ε &gt; 0，都能找到 X &gt; 0，使定义域内所有 x &gt; X 都满足 |f(x) − A| &lt; ε。<a :href="replay(450)">07:30 定义</a></p>
    <p>拿 <math><mfrac><mn>1</mn><mi>x</mi></mfrac></math> 验算。要使它离 0 小于 0.01，取 x &gt; 100 就行。换成任意 ε &gt; 0，取 X = <math><mfrac><mn>1</mn><mi>ε</mi></mfrac></math>，同一个证明仍然成立。</p>
    <table>
      <thead><tr><th>横轴怎样走</th><th>定义检查哪些 x</th><th>板书例子</th></tr></thead>
      <tbody>
        <tr><th>x → +∞</th><td>x &gt; X</td><td><math><mfrac><mn>1</mn><mi>x</mi></mfrac></math> → 0</td></tr>
        <tr><th>x → −∞</th><td>x &lt; −X</td><td>e<sup>x</sup> → 0</td></tr>
        <tr><th>x → ∞</th><td>|x| &gt; X，两端都查</td><td><math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>、<math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math> 的两端都趋于 0</td></tr>
      </tbody>
    </table>
    <figure><img src="../assets/plots/limit-arctan.svg" alt="反正切曲线向右逼近 π/2，向左逼近负 π/2。">
      <figcaption>课堂图解 · arctan x 在右端趋于 <math><mfrac><mi>π</mi><mn>2</mn></mfrac></math>，在左端趋于 −<math><mfrac><mi>π</mi><mn>2</mn></mfrac></math>。两端高度不同，所以 x → ∞ 时没有共同极限。<a :href="replay(798)">13:18 板书</a></figcaption></figure>
  </section>

  <section id="epsilon-delta">
    <h2>靠近一个点 · ε–δ 定义</h2>
    <p>现在把横轴上的目标固定为 x₀。先在纵轴指定容许误差 ε，再在横轴找出半径 δ，使 x 从任意一侧靠近 x₀ 时，函数值都落在指定的误差带内。</p>
    <p class="definition"><b>lim<sub>x→x₀</sub> f(x) = A</b>　任给 ε &gt; 0，都存在 δ &gt; 0，使定义域内每个满足 0 &lt; |x − x₀| &lt; δ 的 x，都有 |f(x) − A| &lt; ε。这里假定定义域中有点可以任意接近 x₀。<a :href="replay(1026)">17:06 定义</a></p>
    <p><b>横着读</b>　x 落在 (x₀ − δ, x₀ + δ) 里，挖掉正中间的 x₀。<br><b>竖着读</b>　|f(x) − A| &lt; ε 等价于 A − ε &lt; f(x) &lt; A + ε。A 是目标高度，绝对值量的是距离。<a :href="replay(1237)">20:37 几何意义</a></p>
  </section>

  <section id="removable-hole">
    <h2>例 1 · 图上缺一个点，怎样证明极限？</h2>
    <p>求 <math><munder><mo>lim</mo><mrow><mi>x</mi><mo>→</mo><mn>1</mn></mrow></munder><mfrac><mrow><msup><mi>x</mi><mn>2</mn></msup><mo>−</mo><mn>1</mn></mrow><mrow><mi>x</mi><mo>−</mo><mn>1</mn></mrow></mfrac></math>。直接代入 1 会得到 <math><mfrac><mn>0</mn><mn>0</mn></mfrac></math>。极限只检查 1 附近且 x ≠ 1 的地方，那里可以约去 x − 1。<a :href="replay(1305)">21:45 原题</a></p>
    <figure><img src="../assets/plots/limit-hole.svg" alt="直线 y=x+1 在 (1,2) 处为空心点。两条竖线之间的曲线在水平误差带内。">
      <figcaption>课堂例题图解 · 取 ε = 0.2。横坐标在 0.8 与 1.2 之间且 x ≠ 1 时，高度一定在 1.8 与 2.2 之间。<a :href="replay(1379)">22:59 约分与作图</a></figcaption></figure>
    <p><b>按定义证明</b>　任给 ε &gt; 0，取 δ = ε。当 0 &lt; |x − 1| &lt; δ 时，函数等于 x + 1，故 |f(x) − 2| = |x + 1 − 2| = |x − 1| &lt; ε。因此极限等于 2。<a :href="replay(1590)">26:30 板书</a></p>
  </section>

  <section id="trig-and-exponential">
    <h2>例 2、3 · 从曲线读极限</h2>
    <table><thead><tr><th>课堂原题</th><th>在图上看哪里</th></tr></thead><tbody>
      <tr><th>例 2　三角函数</th><td>x → x₀ 时，sin x → sin x₀，cos x → cos x₀。在横轴选定 x₀，沿曲线从两侧靠近，读到同一个高度。<a :href="replay(1658)">27:38 正弦图</a></td></tr>
      <tr><th>例 3　指数函数</th><td>x → 0 时，a<sup>x</sup> → 1（a &gt; 0，a ≠ 1）。观察 e<sup>x</sup> 与 e<sup>−x</sup>，一条递增、一条递减，都经过 (0, 1)。<a :href="replay(1750)">29:10 两张图</a></td></tr>
    </tbody></table>
    <div class="point-pair">
    <figure class="example-plot"><img src="../assets/plots/limits-trig.svg" alt="竖线 x=π/6 与正弦、余弦两条曲线相交，分别标出两种高度。"><figcaption>例 2 取 x₀ = <math><mfrac><mi>π</mi><mn>6</mn></mfrac></math>。沿正弦曲线从两侧走到竖线，读到 <math><mfrac><mn>1</mn><mn>2</mn></mfrac></math>；沿余弦曲线走，读到 <math><mfrac><msqrt><mn>3</mn></msqrt><mn>2</mn></mfrac></math>。</figcaption></figure>
<figure class="example-plot"><img src="../assets/plots/limits-exponential.svg" alt="递增和递减的两条指数曲线相交于 (0,1)。"><figcaption>例 3 沿实线 eˣ 或虚线 e⁻ˣ 走向纵轴，两侧最终都靠近高度 1。</figcaption></figure>
    </div>
    <details><summary>例 2 怎样写成 ε–δ 证明？</summary><p>以正弦为例，角用弧度表示。由和差化积与 |sin t| ≤ |t|，得到 |sin x − sin x₀| = 2|cos(<math><mfrac><mrow><mi>x</mi><mo>+</mo><msub><mi>x</mi><mn>0</mn></msub></mrow><mn>2</mn></mfrac></math>) sin(<math><mfrac><mrow><mi>x</mi><mo>−</mo><msub><mi>x</mi><mn>0</mn></msub></mrow><mn>2</mn></mfrac></math>)| ≤ |x−x₀|。取 δ = ε 即可。余弦作差后，把前一个因子换成 |sin(<math><mfrac><mrow><mi>x</mi><mo>+</mo><msub><mi>x</mi><mn>0</mn></msub></mrow><mn>2</mn></mfrac></math>)|，同样至多为 1。</p></details>
  </section>

  <section id="point-value">
    <h2>改动一个点，会改变极限吗？</h2>
    <p>在 x = 1 处读两个量。求 f(1) 时，看竖线 x = 1 上的实心点；求极限时，沿两侧的曲线靠近这条竖线，读趋近的高度。<a :href="replay(1886)">31:26 板书</a></p>
  <p>图中用直线和抛物线分别举例，箭头表示从两侧靠近。</p>
<div class="point-pair">
<figure class="example-plot"><img src="../assets/plots/point-undefined.svg" alt="直线 y=x 在 (1,1) 处挖空，两边的箭头都指向这个空心点。"><figcaption>① x ≠ 1 时 f(x) = x，x = 1 时没有定义。空心圆表示这点没有取到；从左右沿直线靠近，极限仍是 1。</figcaption></figure>
<figure class="example-plot"><img src="../assets/plots/point-redefined.svg" alt="抛物线 y=x² 在 (1,1) 处空心，同一竖线上 (1,2) 是实心点，两侧的曲线都趋向高度 1。"><figcaption>② x ≠ 1 时 f(x) = x²，另规定 f(1) = 2。沿抛物线走向空心圆，两侧都趋于 1；恰好取 x = 1 时，读上方实心点，函数值为 2。</figcaption></figure>
</div>
<p><b>用数字检查第二幅图。</b> 从左取 x = 0.99，得 0.9801；从右取 x = 1.01，得 1.0201。继续缩小距离时，|x² − 1| = |x − 1| · |x + 1|，前一项趋于 0，后一项趋于 2，所以 x² 趋于 1。定义中的 0 &lt; |x − 1| 排除了 x = 1，所以单独规定的 f(1) = 2 不参与极限计算。</p>
</section>

  <section id="one-sided">
    <h2>左右极限判别定理与例 4</h2>
    <p>从 x₀ 的右边靠近，记作 x → x₀⁺，只查 x₀ &lt; x &lt; x₀ + δ。从左边靠近，记作 x → x₀⁻，只查 x₀ − δ &lt; x &lt; x₀。上标指横轴上的来向。<a :href="replay(2166)">36:06 右极限</a> · <a :href="replay(2240)">37:20 左极限</a></p>
    <div class="theorem">
<h3>定理 · 左右极限判别</h3>
<p>当点的两侧都有定义域中的点任意靠近它时，双侧极限等于 A，当且仅当左极限和右极限都等于 A。<a :href="replay(2308)">38:28 判据</a></p>
</div>
    <table><caption>例 4　在 0 的两侧分别读哪一段？</caption>
      <thead><tr><th>输入</th><th>f(x)</th><th>读出的高度</th></tr></thead><tbody>
        <tr><th>x &lt; 0</th><td>x²</td><td>从左靠近，趋于 0</td></tr>
        <tr><th>x = 0</th><td>0</td><td>点值 f(0) = 0</td></tr>
        <tr><th>x &gt; 0</th><td>2<sup>x</sup></td><td>从右靠近，趋于 1</td></tr>
      </tbody></table>
    <figure><img src="../assets/plots/limit-sides.svg" alt="抛物线的左半支抵达原点，右侧指数曲线在 (0,1) 处空心。">
      <figcaption>课堂例题图解 · 左右两支各自有极限，却差了一个单位，所以 lim<sub>x→0</sub> f(x) 不存在。<a :href="replay(2377)">39:37 例 4</a></figcaption></figure>
  </section>

  <section id="properties">
    <h2>函数极限的性质定理</h2>
    <p>趋近方式共有六种：+∞、−∞、∞、x₀⁺、x₀⁻、x₀。选定同一种趋近方式，以下性质都适用。“最终”在有限点附近指 x 足够靠近目标点，在无穷远处指 x 走得足够远。<a :href="replay(2445)">40:45 板书</a></p>
    <div class="theorem">
<h3>唯一性</h3>
<p>在同一趋近方式下，若函数极限存在，则极限值唯一。</p>
</div>
<p>例如 arctan x 在 +∞ 与 −∞ 处的趋近方式不同，两端可以有不同的极限。</p>
<div class="theorem">
<h3>局部有界性</h3>
<p>若函数趋于有限的 A，则在这一趋近过程中，函数值最终有界。</p>
</div>
<p>若极限 A 有限，取 ε = 1，最终就有 |f(x)| &lt; |A| + 1。<a :href="replay(2519)">41:59 板书</a></p>
<div class="theorem">
<h3>局部保号性</h3>
<p>若函数极限为正，则函数值最终为正；若极限为负，则函数值最终为负。</p>
</div>
<p>若 A &gt; 0，取 ε = <math><mfrac><mi>A</mi><mn>2</mn></mfrac></math>，最终 f(x) &gt; <math><mfrac><mi>A</mi><mn>2</mn></mfrac></math> &gt; 0。反过来，若最终 f(x) &gt; 0 且极限存在，只能推出 A ≥ 0。<a :href="replay(2679)">44:39 板书</a></p>
<div class="theorem">
<h3>保不等式性</h3>
<p>在同一趋近方式下，若 f(x) → A、g(x) → B 且最终 f(x) ≤ g(x)，则 A ≤ B。</p>
</div>
<p> <math><mfrac><mn>1</mn><mrow><msup><mi>x</mi><mn>2</mn></msup><mo>+</mo><mn>1</mn></mrow></mfrac></math> &lt; <math><mfrac><mn>1</mn><msup><mi>x</mi><mn>2</mn></msup></mfrac></math>，但 x → +∞ 时两者都趋于 0。<a :href="replay(2816)">46:56 反例看严格小于号</a></p>
  </section>

  <section id="heine">
    <h2>海涅定理 · 用数列检验函数极限</h2>
    <div class="theorem">
<h3>海涅定理</h3>
<p>设定义域中的点能任意接近 x₀（且异于 x₀）。lim<sub>x→x₀</sub> f(x) = A，当且仅当对<b>每一列</b>趋于 x₀ 的定义域内的点 xₙ（xₙ ≠ x₀），都有 f(xₙ) → A。<a :href="replay(2958)">49:18 定理</a></p>
</div>
    <p><b>用法</b>　已知函数极限，任选一列合格的输入都能得到相同的输出极限。反过来，要否定函数极限，找两列趋向同一点、输出却趋向不同值的输入就够了。</p>
    <p>x → 0 时，sin(<math><mfrac><mn>1</mn><mi>x</mi></mfrac></math>) 有没有极限？挑两列都从右边趋于 0 的输入，让正弦里的角分别落在零点和波峰上。<a :href="replay(3169)">52:49 课堂图</a></p>
    <table><thead><tr><th>输入怎样选（n ≥ 1）</th><th>函数值怎样走</th></tr></thead><tbody>
      <tr><th>xₙ = <math><mfrac><mn>1</mn><mrow><mi>n</mi><mi>π</mi></mrow></mfrac></math></th><td>sin(nπ) = 0，恒在零点。</td></tr>
      <tr><th>xₙ = <math><mfrac><mn>1</mn><mrow><mrow><mn>2</mn><mi>n</mi><mi>π</mi></mrow><mo>+</mo><mfrac><mi>π</mi><mn>2</mn></mfrac></mrow></mfrac></math></th><td>sin(2nπ + <math><mfrac><mi>π</mi><mn>2</mn></mfrac></math>) = 1，恒在波峰。</td></tr>
    </tbody></table>
    <figure><img src="../assets/plots/limit-oscillation.svg" alt="在 sin(1/x) 靠近 0 的一段曲线上，圆点在高度 0，三角标记在高度 1。">
      <figcaption>课堂例题图解 · 沿横轴向左读，两列标记都逼近 0，高度却始终不同。两列反例就足以否定同一个极限。<a :href="replay(3306)">55:06 板书</a></figcaption></figure>
    <p>同一方法也能检验 sin x 在无穷远处的极限。让输入取 nπ 和 2nπ + <math><mfrac><mi>π</mi><mn>2</mn></mfrac></math>，两列都趋于 +∞，输出仍分别等于 0 和 1，所以 sin x 在 +∞ 处也没有极限。<a :href="replay(3415)">56:55 板书</a></p>
  </section>

  <section id="programming">
    <h2>程序应用 · 动画切换时位置会跳变吗？</h2>
    <p>做一段两秒的位移动画。前一秒以每秒 100 像素向右走，后一秒减速到每秒 40 像素。第二段该从哪儿画起，才能让物体在切换时保持位置连续？</p>
    <p>第一段 p(t) = 100t，靠近第 1 秒时位置趋于 100。第二段从 100 像素接着走，写成 p(t) = 100 + 40(t − 1)，它的右极限也是 100，切换时的实际位置 p(1) 同样为 100。如果漏掉开头的 100，右极限就变成 0，画面会突然跳回起点。</p>
    <figure class="example-plot"><img src="../assets/plots/keyframe-position.svg" alt="连续方案的两段在第 1 秒的 100 像素处接上。虚线方案却从 0 像素重新出发。"><figcaption>读 t = 1 两侧。实线的斜率改变，但位置在 100 像素处接上。若第二段采用虚线，右侧位置会从 0 像素开始。</figcaption></figure>
<details><summary>运行 Python，查看切换前后三帧</summary>
      <pre><code>def position(t):
    if t &lt; 1:
        return 100 * t
    return 100 + 40 * (t - 1)

for t in (0.99, 1.00, 1.01):
    print(f"{t:.2f}s  {position(t):.1f}px")</code></pre>
      <p>三帧依次是 99.0、100.0、100.4 像素。采样能帮你观察效果，两段公式的左右极限和点值相等才说明接缝处连续。</p>
    </details>
  </section>
</article>
</template>

<style scoped>
.point-pair { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); max-width: 590px; gap: 12px; }
.point-pair figure { margin: 0; }
section { padding: 23px 0; border-bottom: 1px solid var(--line); }
h2 { margin: 0 0 10px; font-size: 25px; line-height: 1.4; }
p { margin: 8px 0; }
a { font-size: .88em; }
.definition, figure, pre { background: var(--panel); }
.definition { padding: 12px 16px; border-left: 3px solid var(--accent); }
figure { max-width: 570px; margin: 14px 0; border: 1px solid var(--line); border-radius: 6px; overflow: hidden; }
figure img { display: block; width: 100%; height: auto; }
figcaption { padding: 4px 12px 10px; font-size: .9em; color: var(--muted); }
table { width: 100%; border-collapse: collapse; margin: 12px 0; }
caption { text-align: left; font-weight: 600; margin-bottom: 5px; }
td, th { padding: 8px; text-align: left; vertical-align: top; border-bottom: 1px solid var(--line); }
thead { background: var(--panel); }
details { margin: 10px 0; }
summary { cursor: pointer; color: var(--accent); }
pre { padding: 14px; overflow-x: auto; font-size: .92em; }
</style>
