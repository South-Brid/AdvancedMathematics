import Sets from './lessons/Sets.vue'
import Functions from './lessons/Functions.vue'
import Limits from './lessons/Limits.vue'
import FunctionLimits from './lessons/FunctionLimits.vue'
import Infinitesimals from './lessons/Infinitesimals.vue'
import LimitRules from './lessons/LimitRules.vue'

export const bookPath = '/books/advanced-mathematics'
export const lessons = [
  {
    slug: 'sets', number: '第一课', title: '数集', duration: '22:28',
    description: '常用数集、区间、邻域与有界集',
    component: Sets,
  },
  {
    slug: 'functions', number: '第二课', title: '函数', duration: '1:40:51',
    description: '分段函数、复合与反函数、函数性质与初等函数',
    component: Functions,
  },
  {
    slug: 'limits', number: '第三课', title: '数列的极限', duration: '1:15:05',
    definition: String.raw`\varepsilon\text{–}N`,
    description: '定义、极限证明、收敛与子列',
    component: Limits,
  },
  {
    slug: 'function-limits', number: '第四课', title: '函数的极限', duration: '57:05',
    definition: String.raw`\varepsilon\text{–}\delta`,
    description: '定义、无穷远处的极限、左右极限与海涅定理',
    component: FunctionLimits,
  },
  {
    slug: 'infinitesimals', number: '第五课', title: '无穷小与无穷大', duration: '30:19',
    description: '无穷小的和与积、极限与误差、无穷大及倒数关系',
    component: Infinitesimals,
  },
  {
    slug: 'limit-rules', number: '第六课', title: '极限的运算法则', duration: '46:32',
    description: '四则运算、因式分解与约分、有理化、最高次项与复合函数',
    component: LimitRules,
  },
]
