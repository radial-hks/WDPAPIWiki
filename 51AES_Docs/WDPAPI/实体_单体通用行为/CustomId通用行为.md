# CustomId通用行为

### 通过CustomId获取实体

```javascript
// 方式一：
const { result } = await App.Scene.GetByTypes(['Static','Path']);
const name = await result['Path']?.[0]?.Get();
console.error(name.result.customId); //商业办公楼

// 方式二：
const {result} = await Object.Get();
console.error(result.customId); //商业办公楼

const res= await App.Scene.GetByCustomId(["myId"]);
console.log(myId);

const obj = res.result[0];
console.log(await obj.Get());
```
    
    
    ```javascript
/*
  Static           静态模型
  Skeletal         骨骼模型
  Hierarchy        结构模型
  ISEHierarchy     ISE结构模型
  Effects          粒子特效
  ModelerWater     水面水体
  ModelerRiver     河道水岸
  ModelerEmbank    挡水岸堤
  Vegetation       区域植被

  RealTimeVideo    实时视频
  Window           窗口
  Poi              POI
  Particle         特效
  Effects          粒子特效
  Text3D           3D文字
  Light            灯光
  Viewshed         可视域
  Path             路径
  Parabola         迁徙图
  Range            区域轮廓
  HeatMap          热力图
  ColumnarHeatMap  柱状热力图
  SpaceHeatMap     点云热力图
  RoadHeatMap      路径热力图
  MeshHeatMap      3D网格热力图
  Raster           栅格图
  HighlightArea    高亮区域
*/
```

### 通过CustomId更新实体

```javascript
// 此示例通过customId更新路径(path)样式
const jsondata = {
  "pathStyle": {
    "type": "solid",
    "width": 120,
    "color": "aa6afeff",
    "passColor": "ffe077ff"
  }
}

const customId = ["myId1", "myId2"];
const res = await App.Scene.UpdateByCustomId(customId, jsondata);
console.log(res);
```

### 通过CustomIds更新实体

```javascript
// 此示例通过customIds更新路径(path)样式
const jsondata = [
  {
    "pathStyle": {
      "type": "solid",
      "width": 120,
      "color": "c4ff5bff",
      "passColor": "ff1bc8ff"
    },
    "customId": "myId1" //分类标识
 },
 {
    "pathStyle": {
      "type": "arrow",
      "width": 200,
      "color": "e2faffff",
      "passColor": "faff7dff"
    },
    "customId": "myId2"
  }
]

const res = await App.Scene.UpdateByCustomIds(jsondata);
console.log(res);
```

### 通过CustomId聚焦实体

```javascript
const jsondata = {
  "rotation": {
      "pitch": -30, //俯仰角, 参考(-90~0)
      "yaw": 0 //偏航角, 参考(-180~180; 0:东; 90:南; -90:北)
  },
  "distanceFactor": 0.4, //参数范围[0.1~1]; 实体占满屏幕百分比
  "flyTime": 1, //过渡时长(单位:秒)
}

const customId = ["myId1", "myId2"];
const res = await App.CameraControl.FocusByCustomId(customId, jsondata);
console.log(res);
```

### 通过CustomId删除实例

```javascript
const customId = ["myId1", "myId2"];
const res = await App.Scene.ClearByCustomId(customId);
console.log(res);
```
