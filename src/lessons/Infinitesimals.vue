<script setup>
const replay = seconds => 'https://www.bilibili.com/video/BV193JS62EPF/?p=5&t=' + seconds
</script>

<template>
<article class="lesson-body">
  <section id="infinitesimal">
    <h2>无穷小 · 先写明趋近过程</h2>
    <p class="definition"><b>定义 1</b>　在指定的变化过程中，若一个量的极限等于 0，就称它为这个过程中的无穷小。数列也适用：若 <MathFormula tex="n \to \infty" /> 时 <MathFormula tex="a_{n} \to 0" />，则 <MathFormula tex="a_{n}" /> 是无穷小。<a :href="replay(74)">01:14 定义</a></p>
    <table><thead><tr><th>原例</th><th>看哪个过程</th><th>怎样判断</th></tr></thead><tbody>
      <tr><th>例 1　<MathFormula tex="\sin x" /></th><td><MathFormula tex="x \to 0" /></td><td><MathFormula tex="\sin x \to 0" />，是无穷小。<a :href="replay(125)">02:05</a></td></tr>
      <tr><th>例 2　<MathFormula tex="\frac{1}{2^{n}}" /></th><td><MathFormula tex="n \to \infty" /></td><td><MathFormula tex="\frac{1}{2}" />、<MathFormula tex="\frac{1}{4}" />、<MathFormula tex="\frac{1}{8}" />、… 每步减半，极限为 0。<a :href="replay(153)">02:33</a></td></tr>
      <tr><th>例 3　<MathFormula tex="a^{x}" /></th><td><MathFormula tex="x \to 0" /></td><td>对 <MathFormula tex="a &gt; 0" />，<MathFormula tex="a^{x} \to 1" />，因此在这个过程中不满足定义。<a :href="replay(182)">03:02</a></td></tr>
    </tbody></table>
    <p>常量 0.0001 的极限仍是 0.0001。无论把它写多少位小数，它都不会继续靠近 0。常量中只有 0 本身是无穷小。<a :href="replay(239)">03:59 板书</a></p>
  </section>

  <section id="finite-sum">
    <h2>定理 1 · 有限个无穷小的和</h2>
    <div class="theorem"><h3>无穷小的和</h3><p>在同一过程中，若 <MathFormula tex="\alpha \to 0" /> 且 <MathFormula tex="\beta \to 0" />，则 <MathFormula tex="\alpha + \beta \to 0" />。逐次相加可推广到任意<b>固定的有限项数</b>。<a :href="replay(290)">04:50 定理</a></p></div>
    <p><MathFormula tex="x \to 0" /> 时，<MathFormula tex="x^{2}" />、<MathFormula tex="x" />、<MathFormula tex="\sin x" /> 分别趋于 0，所以 <MathFormula tex="x^{2} + x + \sin x \to 0" />。证明两项的情形，只需让每项的绝对值都小于 <MathFormula tex="\frac{\varepsilon}{2}" />，就有 <MathFormula tex="|\alpha + \beta | \le |\alpha | + |\beta | &lt; \varepsilon" />。<a :href="replay(347)">05:47 三项和</a></p>
    <p><b>为什么要固定项数？</b> 把 <MathFormula tex="n" /> 个 <MathFormula tex="\frac{1}{n}" /> 加起来，和始终是 1。尽管 <MathFormula tex="\frac{1}{n}" /> 趋于 0，项数也随 <MathFormula tex="n" /> 增长，不能套用定理 1。<a :href="replay(456)">07:36 反例</a></p>
  </section>

  <section id="bounded-product">
    <h2>定理 2 · 有界量乘无穷小</h2>
    <div class="theorem"><h3>有界函数与无穷小的乘积</h3><p>在同一过程中，若 <MathFormula tex="\alpha \to 0" />，且 <MathFormula tex="|g|" /> 最终被某个固定常数 <MathFormula tex="M" /> 所界定，则 <MathFormula tex="\alpha g \to 0" />。因为 <MathFormula tex="|\alpha g| \le M|\alpha |" />，右边可以任意接近 0。<a :href="replay(513)">08:33 定理</a></p></div>
    <p><MathFormula tex="x \to 0" /> 时，<MathFormula tex="\cos (\frac{1}{x} )" /> 虽然振荡，绝对值却始终 <MathFormula tex="\le 1" />，所以 <MathFormula tex="x \cos (\frac{1}{x} ) \to 0" />。同理，<MathFormula tex="n \to \infty" /> 时，<MathFormula tex="|(\frac{1}{n} ) \sin n| \le \frac{1}{n}" />，因此该乘积也趋于 0。<a :href="replay(598)">09:58 板书</a></p>
    <table><thead><tr><th>推论</th><th>为什么能用定理 2</th></tr></thead><tbody>
      <tr><th>1　常数乘无穷小仍是无穷小</th><td>常数 <MathFormula tex="C" /> 本身有界，<MathFormula tex="|C\alpha | = |C| \cdot |\alpha |" />。<a :href="replay(615)">10:15</a></td></tr>
      <tr><th>2　固定有限个无穷小的乘积仍是无穷小</th><td>趋于 0 的量最终有界，两项相乘后仍趋于 0，可以逐项重复。例如 <MathFormula tex="x \sin x \to 0" />（<MathFormula tex="x \to 0" />）。<a :href="replay(729)">12:09</a></td></tr>
    </tbody></table>
    <p><b>相除要另算。</b> 分子、分母都趋于 0，只知道它们各自的极限还不能确定商。比如 <MathFormula tex="x \to 0" /> 时，<MathFormula tex="\frac{5x}{2x} \to \frac{5}{2}" />，而 <MathFormula tex="\frac{x^{2}}{x} \to 0" />。这就是“<MathFormula tex="\frac{0}{0}" /> 型”中的“未定”。<a :href="replay(855)">14:15 对照</a></p>
    <h3>例 4　求 <MathFormula tex="x \to 0" /> 时 <MathFormula tex="x \sin (\frac{1}{x} )" /> 的极限</h3>
    <p>对于 <MathFormula tex="x \ne 0" />，<MathFormula tex="|\sin (\frac{1}{x} )| \le 1" />，因此 <MathFormula tex="|x \sin (\frac{1}{x} )| \le |x|" />。用定理 2，得到极限 0。<a :href="replay(912)">15:12 例 4</a></p>
    <figure class="example-plot"><img src="../assets/plots/shrinking-oscillation.svg" alt="振荡曲线被夹在上下两条虚线之间，靠近原点时两条边界的距离缩到零。"><figcaption>虚线是 <MathFormula tex="y = \pm |x|" />。越靠近 0，曲线可摆动的高度越小；空心点表示原式在 <MathFormula tex="x = 0" /> 无定义。</figcaption></figure>
  </section>

  <section id="limit-error">
    <h2>定理 3 · 极限值加上无穷小</h2>
    <div class="theorem"><h3>有限极限与无穷小的等价关系</h3><p>在同一过程中，<MathFormula tex="f(x) \to A" /> 的充要条件是能写成 <MathFormula tex="f(x) = A + \alpha (x)" />，其中 <MathFormula tex="\alpha (x) \to 0" />。<a :href="replay(974)">16:14 定理</a></p></div>
    <p>正向用，令 <MathFormula tex="\alpha (x) = f(x) - A" />，极限定义就保证这个误差趋于 0。反向用，只要认出“常数 <MathFormula tex="+" /> 趋零误差”，就能读出极限。把例 4 用在这里：<MathFormula tex="3 + x \sin (\frac{1}{x} )" /> 的误差是 <MathFormula tex="x \sin (\frac{1}{x} )" />，所以 <MathFormula tex="x \to 0" /> 时极限为 3。</p>
  </section>

  <section id="infinite">
    <h2>无穷大 · 绝对值和符号分开看</h2>
    <p class="definition"><b>定义 2</b>　设 <MathFormula tex="f" /> 在 <MathFormula tex="x_{0}" /> 的某个去心邻域有定义。若任给 <MathFormula tex="M &gt; 0" />，都存在 <MathFormula tex="\delta &gt; 0" />，使 <MathFormula tex="0 &lt; |x - x_{0}| &lt; \delta" /> 时总有 <MathFormula tex="|f(x)| &gt; M" />，就称 <MathFormula tex="f" /> 为 <MathFormula tex="x \to x_{0}" /> 时的无穷大，记作 <MathFormula tex="f(x) \to \infty" />。<a :href="replay(1060)">17:40 定义</a></p>
    <p>例如 <MathFormula tex="x \to 0" /> 时，要保证 <MathFormula tex="|\frac{1}{x} | &gt; M" />，只需取 <MathFormula tex="\delta = \frac{1}{M}" />。右侧的 <MathFormula tex="\frac{1}{x} \to +\infty" />，左侧的 <MathFormula tex="\frac{1}{x} \to -\infty" />，两侧的绝对值都能超过任意门槛。若最终总有 <MathFormula tex="f(x) &gt; M" />，记作 <MathFormula tex="+\infty" />；若最终总有 <MathFormula tex="f(x) &lt; -M" />，记作 <MathFormula tex="-\infty" />。<a :href="replay(1168)">19:28 三种记号</a></p>
    <h3>例 5　<MathFormula tex="\frac{1}{x^{2}}" /> 在 <MathFormula tex="x \to 0" /> 时趋于哪里？</h3>
    <p>取 <MathFormula tex="\delta = \frac{1}{\sqrt{M}}" />。只要 <MathFormula tex="0 &lt; |x| &lt; \delta" />，就有 <MathFormula tex="\frac{1}{x^{2}} &gt; M" />。左右两侧都为正，所以双侧趋于 <MathFormula tex="+\infty" />。换成 <MathFormula tex="x \to 2" />，极限就是 <MathFormula tex="\frac{1}{4}" />；判断无穷大同样要指定趋近过程。<a :href="replay(1271)">21:11 例 5</a></p>
    <div class="plot-pair">
      <figure class="example-plot"><img src="../assets/plots/infinite-reciprocal.svg" alt="1/x 在零的左边跌破负 4，右边升过正 4。"><figcaption><MathFormula tex="\frac{1}{x}" />，取 <MathFormula tex="M = 4" />。横坐标进入阴影区且 <MathFormula tex="x \ne 0" /> 时，两支分别低于 <MathFormula tex="-4" /> 和高于 4。</figcaption></figure>
      <figure class="example-plot"><img src="../assets/plots/infinite-square.svg" alt="1/x² 在零的左右都越过水平虚线 y=4。"><figcaption><MathFormula tex="\frac{1}{x^{2}}" />，同样取 <MathFormula tex="M = 4" />。只要 <MathFormula tex="0 &lt; |x| &lt; \frac{1}{2}" />，两支都在虚线 <MathFormula tex="y = 4" /> 上方。</figcaption></figure>
    </div>
  </section>

  <section id="infinite-arithmetic">
    <h2>无穷大的乘积、和与未定式</h2>
    <table><thead><tr><th>同一过程中的条件</th><th>结论与板书示例</th></tr></thead><tbody>
      <tr><th>两个因子的绝对值都趋于 <MathFormula tex="\infty" /></th><td>乘积的绝对值也趋于 <MathFormula tex="\infty" />。<MathFormula tex="x \to 0" /> 时，<MathFormula tex="(\frac{1}{x} )(\frac{1}{x^{2}} ) = \frac{1}{x^{3}}" />，其左右两侧符号不同。<a :href="replay(1328)">22:08</a></td></tr>
      <tr><th>无穷大加有界函数</th><td>和仍是无穷大。例如 <MathFormula tex="|\frac{1}{x} + \sin (\frac{1}{x} )| \ge |\frac{1}{x} | - 1" />，右边趋于 <MathFormula tex="+\infty" />。<a :href="replay(1385)">23:05</a></td></tr>
    </tbody></table>
    <p>两个正无穷大相加仍趋于 <MathFormula tex="+\infty" />，相减则要看抵消了多少。例如 <MathFormula tex="x \to +\infty" /> 时，<MathFormula tex="(x+1)-x = 1" />，而 <MathFormula tex="2x-x \to +\infty" />。同样，仅凭分子、分母都趋于 <MathFormula tex="+\infty" /> 也不能确定商。<MathFormula tex="\infty -\infty" /> 和 <MathFormula tex="\frac{\infty}{\infty}" /> 表示待分析的极限形式。<a :href="replay(1601)">26:41 运算对照</a></p>
  </section>

  <section id="reciprocals">
    <h2>定理 4 · 倒数连接无穷大与无穷小</h2>
    <div class="theorem"><h3>倒数关系</h3><p>在同一过程中，若 <MathFormula tex="|f| \to +\infty" />，则 <MathFormula tex="\frac{1}{f} \to 0" />。反过来，若 <MathFormula tex="f \to 0" /> 且在趋近过程中最终处处非零，则 <MathFormula tex="|\frac{1}{f} | \to +\infty" />。<a :href="replay(1658)">27:38 定理</a></p></div>
    <p>给定 <MathFormula tex="M &gt; 0" />，只要 <MathFormula tex="0 &lt; |f| &lt; \frac{1}{M}" />，就有 <MathFormula tex="|\frac{1}{f} | &gt; M" />。这一步同时解释了为什么要先检查分母非零，以及为什么还得另看符号。</p>
    <p><MathFormula tex="n \to \infty" /> 时 <MathFormula tex="n^{2} \to +\infty" />，所以 <MathFormula tex="\frac{1}{n^{2}} \to 0" />。<MathFormula tex="x \to 0" /> 时，<MathFormula tex="\sin x \to 0" />，且在 0 的充分小的去心邻域内非零，所以 <MathFormula tex="|\frac{1}{\sin x} | \to +\infty" />；从左趋近时倒数为负，从右趋近时为正。常函数 0 虽是无穷小，却无法取倒数。<a :href="replay(1795)">29:55 板书</a></p>
  </section>

  <section id="programming">
    <h2>程序应用 · 量化误差会消失吗？</h2>
    <p>把数值存到间距为 <MathFormula tex="h = 2^{-n}" /> 的网格上，每次舍入到最近的格点。增大精度 <MathFormula tex="n" /> 时，同一个数可能一次向上舍入、下一次向下舍入，怎样保证存储值仍趋于原值？</p>
    <p>最远只会舍入半格。把带符号误差写成 <MathFormula tex="h \cdot r" />，就有 <MathFormula tex="|r| \le \frac{1}{2}" />。由<b>定理 2</b>，有界的 <MathFormula tex="r" /> 乘趋于 0 的 <MathFormula tex="h" />，误差趋于 0。再由<b>定理 3</b>，存储值 <MathFormula tex="=" /> 原值 <MathFormula tex="+" /> 误差，因此存储值趋于原值。</p>
    <details><summary>运行 Python，检查 <MathFormula tex="\frac{1}{3}" /> 的舍入误差</summary>
      <pre><code>from fractions import Fraction

value = Fraction(1, 3)
for n in (2, 3, 4, 5):
    step = Fraction(1, 2**n)
    stored = round(value / step) * step
    error = stored - value
    assert abs(error) &lt;= step / 2
    print(n, stored, error)</code></pre>
      <p>四次误差依次是 <MathFormula tex="-\frac{1}{12}" />、<MathFormula tex="\frac{1}{24}" />、<MathFormula tex="-\frac{1}{48}" />、<MathFormula tex="\frac{1}{96}" />。符号交替，每加一位，误差上界就减半。</p>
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
