import Sets from './lessons/Sets.vue'
import Functions from './lessons/Functions.vue'
import Limits from './lessons/Limits.vue'

export const bookPath = '/books/advanced-mathematics'
export const lessons = [
  {
    slug: 'sets', number: '第一课', title: '数集', duration: '22:28',
    description: '常用数集、区间、邻域与有界集',
    sections: { sets: '常用数集', interval: '区间', near: '邻域', bounds: '有界集', programming: '程序场景' },
    component: Sets,
  },
  {
    slug: 'functions', number: '第二课', title: '函数', duration: '1:40:51',
    description: '分段函数、复合与反函数、函数性质与初等函数',
    sections: { definition: '函数与定义域', pieces: '分段函数', combine: '运算与复合', inverse: '反函数', properties: '函数性质', trig: '反三角函数', elementary: '初等函数', programming: '程序场景' },
    component: Functions,
  },
  {
    slug: 'limits', number: '第三课', title: '数列的极限', duration: '1:15:05',
    description: 'ε–N 定义、极限证明、收敛与子列',
    sections: { sequence: '数列与坐标', epsilon: 'ε–N 定义', proof: '按定义证明', properties: '收敛数列的性质', subsequence: '子列与发散', review: '板书速查', programming: '程序场景' },
    component: Limits,
  },
]
