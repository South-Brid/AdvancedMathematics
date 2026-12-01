
<template>
<article class="lesson-body">
<section id="concept">
<h2>概念</h2>
<p>在坐标纸上选一个横坐标，沿竖直方向找曲线。如果这个输入允许使用，就必须恰好找到一个高度，才能把那个高度叫作 f(x)。这解释了为什么不同输入可以得到同一个输出，而一个输入不能同时有两个输出。</p>
<p>接下来有两种自然的操作：把这次的输出交给下一条规则，就得到复合函数；从输出追问最初的输入，就要检查这条规则能否唯一倒推。</p>
</section>
<section id="definitions">
<h2>定义</h2>
<dl class="terms"><dt>函数、定义域、值域</dt><dd>从定义域 D 里取一个 x，按规则 f 得到唯一的 y。所有实际得到的 y 组成值域。判断两个函数是否相同，要看<strong>定义域和对应规则</strong>。<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=678">板书 11:18</a></dd>
<dt>分段与复合</dt><dd>分段函数由输入所在的区间决定采用哪条规则。复合函数 (f ∘ g)(x) = f(g(x)) 要求 x 在 g 的定义域里，且 g(x) 在 f 的定义域里。</dd>
<dt>反函数</dt><dd>若原函数值域中的每个 y 都恰好来自一个 x，则定义 f⁻¹(y) = x。它把值域映回定义域。交换图上各点的两个坐标，原图就关于 y = x 映成反函数图像。</dd>
<dt>四则运算</dt><dd>加、减、乘都取两个函数定义域的交集。做除法，还要删去使分母等于 0 的输入。<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1225">板书 20:25</a></dd>
<dt>基本性质</dt><dd>有界看全部输出能否夹在两个实数之间；单调看输入增大时输出是否保持同一变化方向；奇偶看 f(−x) 与 f(x) 的关系；周期看平移固定距离后能否重复。</dd>
<dt>初等函数</dt><dd>由基本初等函数经过有限次四则运算和复合，在所讨论的区间上用一个式子表示的函数，称为初等函数。</dd></dl>
</section>
<section id="examples">
<h2>课堂案例</h2>
<div class="case" id="definition">
<h3>判断两个式子是否表示同一个函数</h3>
<table><thead><tr><th>老师的对照</th><th>怎么判断</th></tr></thead><tbody>
<tr><td>y = 2x 和 S = 2t</td><td>输入都取实数时，换字母仍是同一个“乘 2”规则。</td></tr>
<tr><td>1 和 x⁰</td><td>按课中约定，x⁰ 要求 x ≠ 0。即使都输出 1，定义域也不同。</td></tr>
<tr><td>√(x²) 和 (√x)²</td><td>前者是 |x|，x 可取任意实数；后者是 x，只在 x ≥ 0 时有意义。取 x = −2 就能分清。</td></tr>
</tbody></table>
<details><summary>定义域从哪里来？函数怎样表示？</summary><p>实际问题先看情境允许哪些输入；只给算式时，取让算式在实数范围内有意义的所有输入。老师列出三种表示法：用公式描述规则，用表格列出对应值，用图像看变化。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=741">12:21</a></p></details>
</div>
<div class="case" id="pieces">
<h3>例 1–3 · 同样输入 −0.5，三个函数各输出什么？</h3>
<p>先在横轴上定位 x，再看这一段怎样算。三者的定义域都是 ℝ，值域各不相同。</p>
<div class="plots">
<figure><img data-plot="sign" src="../assets/plots/sign.svg" alt="符号函数在负半轴取负一，原点取零，正半轴取一。"><figcaption><b>例 1　符号函数</b>　<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=769">12:49</a><br>只问正负。x &lt; 0、x = 0、x &gt; 0 依次输出 −1、0、1。值域 {−1, 0, 1}。</figcaption></figure>
<figure><img data-plot="absolute" src="../assets/plots/absolute.svg" alt="绝对值函数是顶点在原点的 V 形。"><figcaption><b>例 2　绝对值</b>　<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=860">14:20</a><br>读作到 0 的距离。负数取相反数，非负数取自身。值域 [0, +∞)。</figcaption></figure>
<figure><img data-plot="floor" src="../assets/plots/floor.svg" alt="取整函数每级台阶左闭右开，负二点三在负三这一级。"><figcaption><b>例 3　取整函数</b>　<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1128">18:48</a><br>课中记作 [x]，即 ⌊x⌋。取不超过 x 的最大整数，⌊3.2⌋ = 3，⌊−2.3⌋ = −3。值域 ℤ。</figcaption></figure>
</div>
<p>代入 −0.5：符号函数取 −1，绝对值取 0.5，向下取整取 −1。最后一个答案来自 −1 ≤ −0.5 &lt; 0。</p>
</div>
<div class="case" id="combine">
<h3>例 4 · 怎样确定复合函数的输入范围？</h3>
<table><thead><tr><th>课堂例子</th><th>从里往外走</th><th>输入条件</th></tr></thead><tbody>
<tr><td>sin((x²+1)/2)</td><td>x → (x²+1)/2 → sin</td><td>x ∈ ℝ。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1339">22:19</a></td></tr>
<tr><td>√(−1−x²)</td><td>先算 −1−x²，再试着开平方。</td><td>内层总是负数，没有实数输入可用。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1516">25:16</a></td></tr>
<tr><td><b>例 4</b>　√(sin x)</td><td>x → sin x → 开平方</td><td>题设 x ∈ [0, π/2]，内层输出在 [0, 1]。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1562">26:02</a></td></tr>
<tr><td>ln(sin(√x))</td><td>x → √x → sin → ln</td><td>x ≥ 0 且 sin(√x) &gt; 0。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=1647">27:27</a></td></tr>
</tbody></table>
</div>
<div class="case" id="inverse">
<h3>例 5 与板书练习 · 倒推输入后，怎样确定范围？</h3>
<table><thead><tr><th>原函数</th><th>倒推并交换记号</th><th>反函数定义域</th></tr></thead><tbody>
<tr><td>y = 2x</td><td>x = y/2，所以 f⁻¹(x) = x/2。</td><td>ℝ　<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=2239">37:19</a></td></tr>
<tr><td>y = 2x − 1</td><td>2x = y + 1，所以 f⁻¹(x) = (x+1)/2。</td><td>ℝ　<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=2626">43:46</a></td></tr>
<tr><td>y = √x</td><td>x = y²，所以 f⁻¹(x) = x²，只取右半支。</td><td>[0, +∞)　<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=2718">45:18</a></td></tr>
<tr><td><b>例 5</b>　y = 2x³ + 1</td><td>x³ = (y−1)/2，所以 f⁻¹(x) = ∛((x−1)/2)。</td><td>ℝ　<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=2896">48:16</a></td></tr>
</tbody></table>
<div class="plots pair"><figure><img data-plot="root" src="../assets/plots/root.svg" alt="平方根及其反函数右半支平方曲线关于 y 等于 x 对称。"><figcaption>(4, 2) 在 y = √x 上，(2, 4) 就在反函数上。</figcaption></figure>
<figure><img data-plot="log" src="../assets/plots/log.svg" alt="指数与自然对数关于对角线对称，点零一与一零互换。"><figcaption>同样的读法：e⁰ = 1，所以 ln 1 = 0。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5747">指数与对数板书 95:47</a></figcaption></figure></div>
<details><summary>为什么整个抛物线不能直接倒过来？</summary><p>在 ℝ 上，(−1)² 和 1² 都等于 1。倒推会得到两个输入。把平方函数限制到 [0, +∞) 就能唯一倒推。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=2450">40:50</a></p></details>
</div>
<div class="case" id="properties">
<h3>从图像判断有界、单调、奇偶和周期</h3>
<table><thead><tr><th>性质</th><th>判断方法</th><th>课堂板书</th></tr></thead><tbody>
<tr><th>有界</th><td>在指定范围内，找一个固定的 M &gt; 0，使所有 |f(x)| ≤ M。上下界都要有。</td><td>1/x 在 (1, 2) 上介于 1/2 和 1 之间；在 (0, 1] 上，x 越靠近 0，函数值能越大。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=3483">58:03</a></td></tr>
<tr><th>单调</th><td>同一区间任取 x₁ &lt; x₂，比 f(x₁) 和 f(x₂)。严格递增或递减的函数可逆，反函数保持同方向。</td><td>x³ 和 ∛x 都严格递增。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=3615">60:15</a></td></tr>
<tr><th>奇偶</th><td>先看定义域是否关于 0 对称。奇函数满足 f(−x) = −f(x)，图像关于原点对称；偶函数满足 f(−x) = f(x)，关于纵轴对称。</td><td>sin x 是奇函数，1/(1+x²) 是偶函数。若奇函数在 0 有定义，则 f(0) = 0。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4726">78:46</a></td></tr>
<tr><th>周期</th><td>平移 T &gt; 0 后定义域和函数值都重复。若存在最小的正周期，通常把它称作周期。</td><td>sin x 的最小正周期为 2π，tan x 的为 π；常数函数的任意正数都是周期。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5206">86:46</a></td></tr>
</tbody></table>
<details><summary>老师的反例：有周期，却没有最小正周期</summary><p>狄利克雷函数在有理数处取 1，在无理数处取 0。加上任意正有理数 T，都不改变有理性，因此 T 是周期。T/2 仍是正有理数，还能更小。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5388">89:48</a></p></details>
<details><summary>奇偶运算速记</summary><p>在共同的对称定义域上，奇 + 奇仍为奇，偶 + 偶仍为偶。奇 × 奇为偶，奇 × 偶为奇，偶 × 偶为偶。复合时从内向外代入 −x，例如奇函数套奇函数仍为奇。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4846">80:46</a></p></details>
</div>
<div class="case" id="trig">
<h3>例 6 · 用主值范围选出唯一的角</h3>
<p>给一个三角函数值，倒推角度。先给原函数选定一段单调区间，答案才唯一。表中角度均为弧度。</p>
<div class="scroll" tabindex="0" aria-label="反三角函数对照表，可左右滚动"><table class="wide"><thead><tr><th>反函数</th><th>输入</th><th>输出角度（主值）</th><th>方向</th><th>回看</th></tr></thead><tbody>
<tr><th>arcsin x</th><td>[−1, 1]</td><td>[−π/2, π/2]</td><td>递增</td><td><a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=3826">63:46</a></td></tr>
<tr><th>arccos x</th><td>[−1, 1]</td><td>[0, π]</td><td>递减</td><td><a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=3917">65:17</a></td></tr>
<tr><th>arctan x</th><td>ℝ</td><td>(−π/2, π/2)</td><td>递增</td><td><a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4367">72:47</a></td></tr>
<tr><th>arccot x</th><td>ℝ</td><td>(0, π)，按本课约定</td><td>递减</td><td><a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4515">75:15</a></td></tr>
</tbody></table></div>
<details><summary>展开四幅主值曲线</summary><figure style="max-width:620px"><img data-plot="trig" src="../assets/plots/trig.svg" alt="反正弦递增、反余弦递减，均含两端点。反正切递增、反余切递减，曲线两端趋向水平渐近线。"><figcaption>实心点表示能取到的端点。下排虚线是水平渐近线，对应主值区间的开端点。</figcaption></figure></details>
<p><b>板书速算</b>　arccos 0 = π/2，arccos 1 = 0，因为 cos(π/2) = 0、cos 0 = 1。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4116">68:36</a><br>arctan 1 = π/4，arctan(√3/3) = π/6。输入趋向正无穷时，arctan x 趋近 π/2，始终取不到端点。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4384">73:04</a></p>
<details><summary>板书算一遍：arcsin(1/2) 等于多少？</summary><p>sin(π/6) = 1/2，且 π/6 在 [−π/2, π/2] 里，所以答案是 π/6。5π/6 的正弦也等于 1/2，但它超出主值范围。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=4008">66:48</a></p></details>
</div>
<div class="case" id="elementary">
<h3>用基本函数搭出初等表达式</h3>
<table><thead><tr><th>基本类型</th><th>课堂例子与读图要点</th></tr></thead><tbody>
<tr><th>常数、幂</th><td>y = c 是水平线。x、x²、x³、√x、∛x 都是幂函数；定义域取决于指数。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5536">92:16</a></td></tr>
<tr><th>指数、对数</th><td>aˣ 与 logₐ x 互逆，a &gt; 0 且 a ≠ 1。a &gt; 1 时两者递增，0 &lt; a &lt; 1 时两者递减。ln x 就是以 e 为底的对数。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5747">95:47</a></td></tr>
<tr><th>三角、反三角</th><td>sin、cos、tan 等给定角度求值；arcsin、arccos、arctan 等在选定分支上倒推角度。<a href="#trig">查主值表</a></td></tr>
</tbody></table>
<p><strong>怎么组合？</strong> 本课用有限次四则运算和复合来构造初等函数。例如 sin(x²) + 2x + eˣ。<a class="time" href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=5929">98:49</a></p>
<details><summary>写成分段形式，就一定不是初等函数吗？</summary><p>仍要看能否化成一个初等表达式。老师用 |x| 举例：它可以分段写，也可以统一写成 √(x²)，因此是初等函数。<a href="https://www.bilibili.com/video/BV193JS62EPF/?p=2&amp;t=6037">100:37</a></p></details>
</div>
</section>
<section id="programming">
<h2>程序应用</h2>
<h3>点击画布时，鼠标点在原图哪里？</h3>
<p>图片编辑器把原图放大 2 倍，再向右平移 40 像素。绘制时，原图横坐标 100 显示在画布的 240；点击 240 时，选区工具要找回原图的 100。这两个方向恰好是一对反函数。</p>
<p class="math">绘制：x ↦ 2x + 40　　点击：u ↦ (u − 40)/2</p>
<details><summary>看 Python 怎样把坐标还原</summary>
<pre class="example-code"><code>def to_canvas(x):
    return 2 * x + 40

def to_image(u):
    return (u - 40) / 2

assert to_canvas(100) == 240
assert to_image(240) == 100</code></pre>
<p>撤销时顺序倒过来：先减平移量，再除以缩放倍数。若原图横坐标取 [0, 800)，它在画布上覆盖 [40, 1640)；点击这个区间以外，就落在图外。</p></details>
</section>
</article>
</template>

<style scoped>
h1,h2,h3{font-family:"STIX Two Text","SimSun",serif;line-height:1.3}
h2{font-size:26px;margin:0 0 12px}h3{font-size:19px;margin:16px 0 6px}p,figure{margin:6px 0}
section{padding:23px 0;border-bottom:1px solid var(--line);scroll-margin-top:12px}
a,summary{color:var(--accent)}a{text-underline-offset:3px}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:15px}th,td{padding:9px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
thead th{background:var(--panel)}tbody th{font-weight:600}td a,.time{white-space:nowrap;font-size:14px}
.plots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:12px}.pair{grid-template-columns:repeat(2,minmax(0,1fr))}
figure{padding:10px;background:var(--panel);border:1px solid var(--line);border-radius:8px}figure img{width:100%;height:auto;display:block}figcaption{font-size:14px;padding:4px 5px}
.math{font:1.1em/1.5 "Cambria Math","Microsoft YaHei",serif}
details{margin-top:10px}summary{cursor:pointer}details p{padding-left:14px;color:var(--muted)}
@media(max-width:680px){.plots{grid-template-columns:1fr}figure{max-width:440px}th,td{padding:7px 5px}table{font-size:14px}.wide{min-width:510px}.time,td a{font-size:13px}}
.example-code{background:#f4efe6;border:1px solid #d6c8b8;border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.6 Consolas,monospace}
</style>
