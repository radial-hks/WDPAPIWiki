# 窗口 (Window)

**Window** 实体用于在三维空间中的指定坐标处创建一个承载 HTML 内容的平面窗口。支持加载在线网页、本地页面或 DaaS 云盘资源，常用于展示图表、监控画面或详细信息面板。

### 1. 代码示例

```javascript
// 1. 创建 Window 配置对象
// 注意：避免使用 'window' 作为变量名，因为它是浏览器的全局对象
const infoWindow = new App.Window({
  "location": [121.50007292, 31.22579403, 30],
  "windowStyle": {
    // 支持三种 URL 形式：
    // 1. 在线: "http://..."
    // 2. 本地: "file:///..."
    // 3. DaaS: "daas://..." (推荐)
    "url": "http://wdpapi.51aes.com/doc-static/images/static/echarts.html",
    "size": [500, 350],   // [宽, 高] (像素)
    "offset": [0, 0]      // 相对于坐标中心的偏移 [x, y]
  },
  "entityName": "myWindowName",
  "customId": "myWindowId",
  "customData": {
    "data": "myCustomData"
  },
  "bVisible": true,
  "visible2D": {
    "camera": {
      "hideDistance": 2000,   // 隐藏距离 (米)
      "hideType": "default",  // 超出距离表现: none/default
      "scaleMode": "2D"       // 透视模式: 2D(不缩放)/3D(近大远小)
    },
    "interaction": {
      "hoverTop": true        // 鼠标悬停时置顶
    },
    "entity": {
      "overlapOrder": 1       // 2D模式下的层级 [1~10]
    }
  }
});

// 2. 添加到场景
const res = await App.Scene.Add(infoWindow, {
  calculateCoordZ: {
    coordZRef: "surface", // surface:表面; ground:地面; altitude:海拔
    coordZOffset: 50      // 高度偏移 (米)
  }
});
```

---

### 2. 参数详解

#### 基础构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **location** | Array | **是** | 坐标位置 `[x, y, z]` |
| **windowStyle** | Object | **是** | 窗口样式配置，详见下表 |
| **visible2D** | Object | 否 | 2D/3D可见性与交互配置，详见下表 |
| **bVisible** | Boolean | 否 | 全局可见性 (`true`/`false`) |
| **entityName** | String | 否 | 实体名称 |
| **customId** | String | 否 | 自定义ID，便于索引 |
| **customData** | Object | 否 | 用户自定义数据 |

#### 样式配置 (windowStyle)

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **url** | String | **是** | **页面地址**。支持三种格式：<br>1. **DaaS云盘** (推荐): `daas://...`<br>2. **在线地址**: `http(s)://...`<br>3. **本地地址**: `file:///D:/...` |
| **size** | Array | **是** | 窗口尺寸 `[宽, 高]` (单位: 像素) |
| **offset** | Array | 否 | 偏移量 `[x, y]` (单位: 像素)。<br>相对于 location 坐标在屏幕上的投影点偏移，支持负数。 |

#### 可见性配置 (visible2D)

| 分类 | 参数名 | 类型 | 取值范围 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| **camera** | hideDistance | Number | >0 | 相机超过此距离(米)时隐藏实体 |
| | hideType | String | none, default | 超出距离后的表现: <br>`none`: 不显示<br>`default`: 显示圆圈 |
| | scaleMode | String | 2D, 3D | 透视影响: <br>`2D`: 不随距离缩放，受 overlapOrder 影响<br>`3D`: 随距离近大远小 |
| **interaction**| hoverTop | Boolean| true, false | 鼠标悬停时是否置于最上层 |
| **entity** | overlapOrder | Number | [1~10] | 2D模式下的层级权重，数值越大越靠前 |

#### 效果预览
![](http://wdpapi-admin.51aes.com/public/content/f16110e0-8429-11ee-ab41-9d9663a4fa04.jpeg)

---

### 3. 进阶指南：DaaS 云盘资源加载

推荐使用 `daas://` 协议加载 HTML 资源，相比本地或在线地址具有显著优势。

#### 核心优势
*   **免部署**：无需搭建 Web 服务器，直接上传 HTML 至 DaaS 云盘即可读取。
*   **跨平台兼容**：同一资源链接适用于云端渲染、私有化部署及 LITE 版，交付迁移时无需修改代码或迁移文件。

#### 操作流程
1.  **上传**：在 DaaS 平台（云端/私有化/LITE）的“DaaS云盘”中上传 HTML 文件。
2.  **依赖管理**：若 HTML 引用了 CSS、图片、JS 等资源，请将它们一并上传至云盘的**同一目录**下。
3.  **获取链接**：复制 HTML 文件的 daas 链接，例如 `daas://977c1f70f13948788831b50ce845996f`。
4.  **使用**：将链接填入 `windowStyle.url` 中。

#### URL 参数传递 (Query Parameters)
支持在 DaaS 链接后通过 `?` 传递参数，用于控制页面逻辑或传递数据：

| 场景 | 示例 URL |
| :--- | :--- |
| **用户认证** | `daas://...?token=123456789` |
| **国际化** | `daas://...?lang=zh-CN` |
| **暗黑模式** | `daas://...?darkMode=true` |
| **内容过滤** | `daas://...?category=electronics` |
| **分页/排序** | `daas://...?page=2&sort=price_asc` |
| **API参数** | `daas://...?user_id=123` |
| **避免缓存** | `daas://...?ts=202408091200` (加时间戳) |

> **注意**：如果页面涉及动态数据请求，在内网环境下需照常配置白名单。

---

### 4. 成员函数 (Methods)

```javascript
const obj = new App.Window({...});
```

#### `Update(data)`
*   **用途**：更新 Window 实体的属性。
*   **参数**：`data` (Object) - 结构同 `Add` 或构造函数中的参数。

#### `SetVisible(visible)`
*   **用途**：控制实体的显示与隐藏。
*   **参数**：`boolean` - `true` 显示；`false` 隐藏。

#### `Get()`
*   **用途**：获取当前 Window 实体的所有属性信息。

#### `Delete()`
*   **用途**：从场景中删除该实体。