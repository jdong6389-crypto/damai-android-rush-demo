# 配置说明

普通使用只需双击 `start-console.bat`，填写设置并启动。控制台会按公开模板重新生成对应配置。手动编辑过的同名文件可能被覆盖。运行期间控制台禁止保存或再次启动。

## 手动运行 BAT

仅在不使用控制台时，复制 `config/` 下对应的 `.jsonc.example` 文件，去掉末尾的 `.example`，再编辑副本。真实配置只保存在本机。

| 模式 | 本机配置文件 | 启动入口 |
| --- | --- | --- |
| 额外选择型演练 | `rehearsal.jsonc` | `start.bat` |
| 额外选择型正式 | `formal.jsonc` | `start-formal.bat` |
| 预约连点型演练 | `preselected-rehearsal.jsonc` | `start-preselected.bat` |
| 预约连点型正式 | `preselected-formal.jsonc` | `start-preselected-formal.bat` |

## 时间和提交

- `sell_start_time` 使用带时区的 ISO 时间，格式为 `YYYY-MM-DDTHH:MM:SS+08:00`。四份模板默认均为 `null`。演练留空会立即执行。正式任务必须填未来时间，已过的时间会被拒绝。
- `cta_first_tap_delay_ms` 是开售后推迟首击的毫秒数，默认 `0`。控制台支持 `0–2000` 的整数，预设可直接填入 `0`、`10`、`20`。留空时间时此值不起作用。
- 直接运行预约演练的 `start-preselected.bat`、`start-preselected-t10.bat`、`start-preselected-t20.bat`，会分别临时覆盖延迟为 `0`、`10`、`20`。自定义其他延迟请使用控制台。直接运行正式 BAT 时核对正式文件的延迟与环境变量 `HATICKETS_CTA_FIRST_TAP_DELAY_MS`。
- `if_commit_order` 决定是否尝试提交订单。演练模板为 `false`，正式模板为 `true`。直接运行 BAT 时请核对实际文件内容，切勿只看文件名。

## 页面与人员

- `preselected_sku: true` 沿用 App 预选，不使用场次和票档顺序，也不在失效后自动换档。
- `preselected_sku: false` 按页面位置选票。`session_index` 和 `price_index` 分别从 `1` 开始，缺货但仍显示的卡片也要计入。没有场次选择时，`session_index` 填 `null`。
- `skip_attendee_selection: true` 和 `skip_quantity_adjustment: true` 沿用手机上的观演人和票数。若关闭观演人预选，快速流程按 `users` 人数顺序勾选，请在手机上核对实际名单。
- `serial` 在只连接一台设备时可填 `null`。连接多台设备时用 `check-device.bat` 查看序列号。
- 默认 `auto_navigate: false`。请先在手机上登录并打开目标演出详情页，不需要在文件中写入演出关键词。
