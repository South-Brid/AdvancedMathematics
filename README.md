# 高等数学 · 学习书架

Vue 3 + Vite 本地学习项目。首页是书架，打开《高等数学》后可从目录进入各课讲义。

## 本地运行

使用 Node.js 22.12 或兼容的新版本，在仓库根目录执行：

```sh
npm ci
npm run dev
```

打开 http://127.0.0.1:5173 。用 `npm run build` 生成 `dist/`，用 `npm run preview` 预览构建结果。静态部署时将应用路由回退至 index.html。

## 维护课程

- `src/course.js` 登记课名、时长和课程组件。
- `src/lessons/` 存放 Vue 讲义，按课堂顺序逐个知识点配板书原例，章末保留程序应用；阅读页目录取自各节标题。
- `src/assets/plots/` 保存随应用打包的 SVG。需要重绘时，安装 Python 的 Matplotlib 和 NumPy，运行根目录对应的绘图脚本。
- 根目录三份 HTML 是迁移前的独立离线版本，仍可双击阅读。后续课程在 Vue 项目中维护。

## 讲义公式库

在任意 Vue 讲义中使用全局组件 `<MathFormula>`。`tex` 接受 LaTeX，`display` 用于独立成行的推导。静态属性里的反斜杠只写一次。

```vue
<MathFormula tex="\frac{n}{n+1}" />
<MathFormula display tex="\lim_{x\to1}\frac{2x^2-x+3}{x+1}=2" />
```

| 用途 | LaTeX 写法 |
| --- | --- |
| 分式 | `\frac{a}{b}` |
| 极限 | `\lim_{x\to0} f(x)` |
| 平方根、立方根 | `\sqrt{x}`、`\sqrt[3]{x}` |
| 求和、积分 | `\sum_{k=1}^{n} k`、`\int_a^b f(x)\,dx` |
| 集合与希腊字母 | `\mathbb{R}`、`\in`、`\varepsilon`、`\delta` |

组件使用本地 KaTeX 生成 MathML。完整命令可查 [KaTeX 符号表](https://katex.org/docs/supported.html)。
