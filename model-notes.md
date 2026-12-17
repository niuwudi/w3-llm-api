# 模型选型与成本笔记

> 模型：DeepSeek · deepseek-v4-pro ｜ 测试日期：2026-12-17 ｜ 测试人：niuwudi

## 一、我怎么测的

- 同一道注水题：甲单独开 6 小时注满、乙单独开 3 小时注满，两管同时开几小时注满？（正确答案：2 小时）
- 4 种设置各跑 1 次：
  - A 默认（不传 thinking 参数）
  - B `thinking=enabled`，`reasoning_effort=medium`
  - C `thinking=enabled`，`reasoning_effort=high`
  - D `thinking=disabled`
- 记录：耗时、prompt_tokens、completion_tokens、total_tokens、reasoning_tokens、答案质量

## 二、实测数据（2026-12-17，单次）

| 设置 | 耗时 | prompt_tokens | completion_tokens | total_tokens | reasoning_tokens | 答案 |
|---|---|---|---|---|---|---|
| A 默认（不传 thinking） | 10.9 秒 | 121 | 254 | 375 | 140 | 2 小时 ✓ |
| B thinking=on, medium | 4.6 秒 | 121 | 280 | 401 | 158 | 2 小时 ✓ |
| C thinking=on, high | 4.5 秒 | 121 | 239 | 360 | 132 | 2 小时 ✓ |
| D thinking=disabled | 4.4 秒 | 42 | 242 | 284 | None（已关） | 2 小时 ✓ |

## 三、我看到的规律

1. **不传 thinking 不等于关掉思考**：A 组 reasoning_tokens=140，`deepseek-v4-pro` 默认就开着思考；要关闭必须显式传 `{"thinking": {"type": "disabled"}}`。
2. **关掉思考后 prompt_tokens 从 121 降到 42**：thinking 模式会额外塞进约 79 个 token 的"思考模板"，所以开思考在输入侧也更贵。
3. **单次耗时不能当结论**：A 10.9 秒、B 4.6 秒、C 4.5 秒，但答案质量一样；耗时受网络波动影响大，要比较应同一题多跑几次取平均。
4. **思考比答案更费 token**：B/C 的 reasoning 占 completion 一半以上（158/280、132/239）。
5. **这道简单题上关思考不掉质量**：四组都答对，D 组 total_tokens 最低（284）；复杂推理题才值得开 thinking。
6. **输出格式与 thinking 无关**：A–D 全部带 LaTeX 公式，终端里难读；要简洁输出得在 prompt 里写格式约束（如"不要用 LaTeX，用纯文本作答"）。

## 四、选型原则（先记这几条，后面项目里继续补）

- 简单分类 / 抽取 / 格式转换 → 关思考（`thinking=disabled`）：快、省 token
- 复杂推理 / 多步计算 / 分析 → 开思考；先用 medium，不够再 high
- 便宜任务别上 high
- 要稳定的返回格式 → 用 prompt 约束或结构化输出（JSON）
- 同一问题比较不同设置时：固定 prompt、多跑几次取平均、分开统计 prompt / completion / reasoning

## 五、下一步待验证

- 在更难的推理题上对比 disabled / medium / high 的正确率
- 查 DeepSeek 价格页单价，把 token 换算成"每次调用多少钱"
- 多轮对话里每轮重发历史，成本会线性上升 → 之后用上下文压缩 / 缓存优化验证
