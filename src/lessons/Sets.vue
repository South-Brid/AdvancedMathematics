<script setup>
import { computed, ref } from 'vue'

const left = ref(false)
const right = ref(false)
const radius = ref(1)
const omit = ref(false)
const low = computed(() => 2 - radius.value)
const high = computed(() => 2 + radius.value)
const intervalName = computed(() => {
  if (left.value !== right.value) return '半开半闭区间'
  return left.value ? '闭区间' : '开区间'
})
</script>

<template>
<article class="lesson-body">
<section id="concept">
<h2>概念</h2>
<p>给你一个数，怎样判断它属于哪一类？把满足同一个条件的数收在一起，就得到一个数集。判断归属时，问“这个数满足条件吗”；比较两个集合时，问“小集合中的每个数，都在大集合里吗”。</p>
<p>把实数放到数轴上，还能问三个问题：取哪一段？离某个中心有多近？能不能把所有点夹在两个有限位置之间？这三个问题分别引出区间、邻域和有界集。</p>
</section>
<section id="definitions">
<h2>定义</h2>
<dl class="terms">
<dt>元素与子集</dt><dd>x ∈ S 表示 x 属于集合 S。A ⊆ B 表示对每个 x ∈ A，都有 x ∈ B。</dd>
<dt>常用数集</dt><dd>ℕ⁺ 是正整数集，ℕ 在本课中还包含 0，ℤ 包含所有整数。ℚ 中的数可写成两个整数之比，分母非零。ℝ 包含有理数和无理数。</dd>
<dt>区间</dt><dd>设 a &lt; b。(a, b) 包含满足 a &lt; x &lt; b 的所有实数；[a, b] 把两个端点也算进去。[a, b) 只包含左端点，(a, b] 只包含右端点。</dd>
<dt>邻域</dt><dd>给定中心 a 和半径 δ &gt; 0，|x − a| &lt; δ 的所有点构成邻域 (a − δ, a + δ)。再加上 x ≠ a，距离条件就成为 0 &lt; |x − a| &lt; δ，这叫去心邻域。</dd>
<dt>有界集</dt><dd>若存在实数 m、M，使集合 S 中每个 x 都满足 m ≤ x ≤ M，则 S 有界。m 是一个下界，M 是一个上界，二者都可以取在集合外。</dd>
</dl>
</section>
<section id="examples">
<h2>课堂案例</h2>
<div class="case" id="sets">
<h3>怎样从小数判断它属于哪个数集？</h3>
<figure><div class="board">
<div class="layer"><b>ℝ</b> 实数 <small>√2，π</small>
  <div class="layer"><b>ℚ</b> 有理数 <small>½</small>
    <div class="layer"><b>ℤ</b> 整数 <small>−3</small>
      <div class="layer"><b>ℕ</b> 自然数 <small>0</small>
        <div class="layer"><b>ℕ⁺</b> 正整数 <small>1，2，…</small></div>
      </div>
    </div>
  </div>
</div></div>
<figcaption class="caption">外框包含内框。比如 −3 同时落在 ℤ、ℚ 和 ℝ 里。</figcaption></figure>
<p class="caption"><strong>课堂例</strong>　1.2 = 6/5，0.333… = 1/3。一个有限，一个无限循环，都能写成整数之比，所以都是有理数。</p>
<a class="replay" href="https://www.bilibili.com/video/BV193JS62EPF/?p=1&amp;t=125">回看有理数板书 · 02:05</a>
</div>
<div class="case" id="interval">
<h3>把 1 &lt; x &lt; 3 画到数轴上</h3>
<figure><div class="board">
<output id="intervalText" for="left right" aria-live="polite">{{ intervalName }}　{{ left ? "[" : "(" }}1, 3{{ right ? "]" : ")" }}　⇔　1 {{ left ? "≤" : "&lt;" }} x {{ right ? "≤" : "&lt;" }} 3</output>
<div class="axis" style="--lo:20%;--hi:80%" aria-hidden="true"><div class="segment"></div><span id="leftDot" :class="{ closed: left }" class="point" style="--x:20%">1</span><span id="rightDot" :class="{ closed: right }" class="point" style="--x:80%">3</span></div>
<div class="controls"><label><input v-model="left" type="checkbox" id="left"> 包含 1</label><label><input v-model="right" type="checkbox" id="right"> 包含 3</label></div></div>
<figcaption class="caption">● 取到端点，用方括号；○ 排除端点，用圆括号。</figcaption></figure>
<p class="caption"><strong>课堂例</strong>　老师把 {x | 1 &lt; x &lt; 3} 写成 (1, 3)，在 1 和 3 处各画一个空心点。</p>
<a class="replay" href="https://www.bilibili.com/video/BV193JS62EPF/?p=1&amp;t=222">回看开区间板书 · 03:42</a>
<details><summary>展开课堂上的四个无穷区间例子</summary><p>先找端点，再看方向。例如 x ≤ 2，在 2 处画实心点，向左延伸。</p><img data-plot="rays" src="../assets/plots/rays.svg" class="plot" alt="x 大于 1：从 1 空心向右。x 大于等于 2：从 2 实心向右。x 小于 0：从 0 空心向左。x 小于等于 2：从 2 实心向左。"><a class="replay" href="https://www.bilibili.com/video/BV193JS62EPF/?p=1&amp;t=695">回看四个例子的板书 · 11:35</a></details>
</div>
<div class="case" id="near">
<h3>把距离条件翻译成左右端点</h3>
<figure><div class="board">
<output id="nearText" for="radius omit" aria-live="polite">{{ omit ? "0 &lt; " : "" }}|x − 2| &lt; {{ radius }}　⇔　x ∈ {{ omit ? "(" + low + ", 2) ∪ (2, " + high + ")" : "(" + low + ", " + high + ")" }}</output>
<div class="axis" id="nearAxis" :style="{ '--lo': (50 - 20 * radius) + '%', '--hi': (50 + 20 * radius) + '%' }" aria-hidden="true"><div class="ruler"><span>δ</span></div><div class="segment"></div><span class="point" id="low" style="--x:var(--lo)">{{ low }}</span><span class="point" :class="{ closed: !omit }" id="center" style="--x:50%">2</span><span class="point" id="high" style="--x:var(--hi)">{{ high }}</span></div>
<div class="controls"><label>半径 δ <input v-model.number="radius" type="range" id="radius" min="0.5" max="2" step="0.5"></label><label><input v-model="omit" type="checkbox" id="omit"> 去掉中心</label></div></div>
<figcaption class="caption">从中心向两边各走 δ，取两端之间的点；挖掉中心就是去心邻域。</figcaption></figure>
<details><summary>老师怎样从绝对值画出邻域？</summary><p>板书取中心 a、半径 δ &gt; 0。把 |x − a| &lt; δ 拆成 −δ &lt; x − a &lt; δ，三边同时加 a，得到 a − δ &lt; x &lt; a + δ。上图取 a = 2，可拖动半径练习。</p><a class="replay" href="https://www.bilibili.com/video/BV193JS62EPF/?p=1&amp;t=969">回看邻域推导 · 16:09</a></details>
</div>
<div class="case" id="bounds">
<h3>开区间能不能有界？</h3>
<figure><img data-plot="bounds" src="../assets/plots/bounds.svg" class="plot" alt="上图是 0 和 1 之间的开区间。下图是向左右无限延伸的离散整数点。">
<figcaption class="caption"><strong>课堂例</strong>　(0, 1) 里的数都被 0 和 1 夹住，因此有界。整数集 ℤ 向两边无限延伸，因此无界。</figcaption></figure>
<a class="replay" href="https://www.bilibili.com/video/BV193JS62EPF/?p=1&amp;t=1260">回看有界与无界板书 · 21:00</a>
<details><summary>端点没取到，为什么也能作界？</summary><p>上界只需大于或等于集合里的每个数。所以 1 是 (0, 1) 的上界，2 也是。最大值还必须属于集合本身。</p></details>
</div>
</section>
<section id="programming">
<h2>程序应用</h2>
<h3>接口延迟分桶</h3>
<p>一次请求耗时正好 100 ms，该进哪个桶？假设监控按 [0, 100)、[100, 300)、[300, +∞) 统计。100 属于第二个桶，300 属于第三个。每个非负耗时恰好落入一个区间，统计时不会重复或遗漏。</p>
<details><summary>看 Python 怎样处理端点</summary>
<pre class="example-code"><code>def latency_bucket(ms):
    if ms &lt; 0:
        raise ValueError("耗时必须非负")
    if ms &lt; 100:
        return "[0, 100)"
    if ms &lt; 300:
        return "[100, 300)"
    return "[300, +∞)"

print([latency_bucket(ms) for ms in (99, 100, 300)])</code></pre>
<p>第二个判断只写 <code>ms &lt; 300</code> 就够了。走到这一行时，前面的判断已经保证了 <code>ms ≥ 100</code>。</p></details>
</section>
</article>
</template>

<style scoped>
h1,h2,p,figure{margin:0}
h1,h2{font-family:"STIX Two Text","SimSun",serif}
h2{font-size:26px;margin-bottom:10px}

section{min-width:0;padding:19px 0;border-bottom:1px solid var(--line)}
.board{border:1px solid #d6c8b8;border-radius:8px;padding:15px 19px;min-height:174px;background-color:var(--panel);background-image:linear-gradient(90deg,var(--grid) 1px,transparent 1px),linear-gradient(var(--grid) 1px,transparent 1px);background-size:18px 18px}
.layer{border:1px solid #c7a78e;border-radius:5px;padding:2px 7px 4px 11px;background:#f5ebe0}
.layer .layer{margin-left:9px;background:#eedfce}
.layer .layer .layer{background:#e7d2bb}
.layer .layer .layer .layer{background:#dfc2a9}
.layer .layer .layer .layer .layer{background:#d6b097}
.layer b{font-family:"Cambria Math","Microsoft YaHei",sans-serif;margin-right:5px}
.layer small{float:right;font:16px/1.55 "Cambria Math",serif}
.formula,output,.point,.ruler{font-family:"Cambria Math","Microsoft YaHei",serif;font-variant-numeric:tabular-nums}
output{display:block;font-size:clamp(16px,1.8vw,20px);text-align:center}
.axis{position:relative;height:67px;margin:6px 8px}
.axis::before{content:"";position:absolute;inset:29px 0 auto;border-top:2px solid var(--axis)}
.axis::after{content:"";position:absolute;right:-1px;top:25px;border:5px solid transparent;border-right:0;border-left:8px solid var(--axis)}
.segment{position:absolute;left:var(--lo);width:calc(var(--hi) - var(--lo));top:26px;height:8px;background:var(--accent)}
.point{position:absolute;left:var(--x);top:22px;transform:translateX(-50%);display:grid;justify-items:center;gap:2px;white-space:nowrap}
.point::before{content:"";width:12px;height:12px;border:2px solid var(--accent);border-radius:50%;background:var(--panel)}
.point.closed::before{background:var(--accent)}
.controls{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px 18px;margin-top:8px;font-size:14px}
label,summary{cursor:pointer}
input{accent-color:var(--accent);vertical-align:middle}
input[type=range]{width:76px}
.ruler{position:absolute;left:50%;width:calc(var(--hi) - 50%);top:1px;height:8px;border:solid var(--accent);border-width:0 1px 1px;text-align:center;color:var(--accent);line-height:0}
.ruler span{background:var(--panel);padding:0 3px}
.caption{margin-top:8px}
.plot{width:100%;height:auto;display:block;border:1px solid #d6c8b8;border-radius:8px}
.replay{font-size:14px;display:inline-block;margin-top:6px}
details{margin-top:8px;font-size:14px;color:var(--muted)}
details p{margin:4px 0}
summary,a{color:var(--accent)}
@media(max-width:760px){.board{min-height:auto;padding:14px}.layer{padding-left:7px}.layer .layer{margin-left:4px}}
.example-code{background:#f4efe6;border:1px solid #d6c8b8;border-radius:8px;padding:12px 14px;overflow-x:auto;font:14px/1.6 Consolas,monospace}
</style>
