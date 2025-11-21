### Add (往场景里添加 entity)

```javascript
await App.Scene.Add(obj, {
  "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
    "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
    "coordZOffset": 50   // 高度(单位:米)
  }
});
```

#### 参数描述

| 参数 | 子参数 | 类型 | 必填 | 取值范围 | 备注 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **object** | - | Array \| Object | ✅ | - | 对象数组或对象 |
| **calculateCoordZ** | coordZRef | string | 可选 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔 |
| | coordZOffset | number | 可选 | - | 高度(单位:米) |

> **Tips:** `calculateCoordZ` 最高优先级; 缺省时采用 obj 里的坐标 coordz

#### 返回:
```json
{
    "success": true, // true, false
    "message": "",
    "result": {
        "object": {}, // "objects": [],
        "sceneChangeInfo": {}
    }
}
```

---

### Update (多个相同类型对象统一更新)

```javascript
await App.Scene.Update([obj, obj, ...],
    { poiStyle: { ... } }, {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

#### 返回:
```javascript
{
    success: true,
    message: '',
    result: {
        sceneChangeInfo: {
            updated: [obj1, obj2]
        }
    }
}
```

---

### Updates (多个类型对象更新)

```javascript
await App.Scene.Updates([
    { object: entityObj1, jsonData: entityObj1Json},
    { object: entityObj2, jsonData: entityObj2Json},
], {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

#### 返回:
```javascript
{
    success: true,
    message: '',
    result: {
        sceneChangeInfo: {
            updated: [obj1, obj2]
        }
    }
}
```

---

### Create (批量添加相同分类的 entity)

> **Tips:** 以下调用详情见：实体通用行为

```javascript
await App.Scene.Create({
    ... // 默认属性值
}, [{\n   ... // 批量属性值
}], {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
      }
   }
);
```

#### 返回:
```json
{
    "success": true, // true, false
    "message": "",
    "result": {
        "objects": [obj, ...],
        "sceneChangeInfo": {}
    }
}
```

---

### Creates (批量添加不同分类的 entity)

```javascript
await App.Scene.Creates([{
    ... // 批量属性值
}], {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
      }
   }
);
```

#### 返回:
```json
{
    "success": true, // true, false
    "message": "",
    "result": {
        "objects": [obj, ...],
        "sceneChangeInfo": {}
    }
}
```

---

### 查询与获取 (Get Methods)

**GetAll (获取场景中所有 entity 对象)**
```javascript
await App.Scene.GetAll();
```

**GetByEids (通过 eid 获取对象)**
```javascript
await App.Scene.GetByEids(['-9151314316185345952', '-9151314316965221260', ...]);
```

**GetByEntityName (通过 entityName 获取 entity)**
```javascript
await App.Scene.GetByEntityName(['name01', 'name02', ...]);
```

**GetByCustomId (通过 customId 获取 entity)**
```javascript
await App.Scene.GetByCustomId(['cuId01', 'cuId02', ...]);
```

**GetByTypes (通过类型获取 entity)**
```javascript
await App.Scene.GetByTypes(['Poi', 'Static', ...]); //更多类型查看: 实体类型表
```

---

### 删除与清理 (Delete & Clear Methods)

**Delete (批量删除 entity)**
```javascript
await App.Scene.Delete([obj, obj, ...]);
```

**ClearByTypes (批量删除 entity)**
```javascript
await App.Scene.ClearByTypes(['xxx', 'xxx', ...]);
/*
  Static           静态模型
  Skeletal         骨骼模型
  Hierarchy        结构模型
  ISEHierarchy     ISE结构模型
  Effects          粒子特效
*/

/*
  RealTimeVideo    实时视频
  Window           窗口
  Poi              POI
  Particle         特效
  Effects          粒子特效
  Light            灯光
  Text3D           3D文字
  Viewshed         可视域
  Path             路径
  Parabola         迁徙图
  Range            区域轮廓
  HeatMap          热力图
  ColumnarHeatMap  柱状热力图
  SpaceHeatMap     点云热力图
  RoadHeatMap      路径热力图
  Raster           栅格图
  HighlightArea    高亮区域
*/
```

**ClearByObjects (批量删除 entity)**
```javascript
await App.Scene.ClearByObjects([obj, obj, ...]);
```

**ClearByEids (批量删除 entity)**
```javascript
await App.Scene.ClearByEids(['xxx', 'xxx', ...]);
```

**Covering.Clear (删除场景中所有覆盖物)**
```javascript
await App.Scene.Covering.Clear();
```

**ClearByCustomId (通过 customId 批量删除)**
```javascript
await App.Scene.ClearByCustomId(['xxx', 'xxx', ...]);
```

**ClearByEntityName (通过 entityName 批量删除)**
```javascript
await App.Scene.ClearByEntityName(['xxx', 'xxx', ...]);
```

---

### 按属性更新 (Update By Attribute)

**UpdateByCustomId (通过 customId 批量更新同类 entity)**
```javascript
await App.Scene.UpdateByCustomId(['xxx', 'xxx', ...], { poiStyle: { ... } }, {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

**UpdateByCustomIds (通过 customId 批量更新不同类 entity)**
```javascript
await App.Scene.UpdateByCustomId([
        { customId: 'cuId01', poiStyle: { ... } },
        { customId: 'cuId02', pathStyle: { ... } }
    ], {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

**UpdateByEntityName (通过 entityName 批量更新同类 entity)**
```javascript
await App.Scene.UpdateByEntityName(['xxx', 'xxx', ...], { poiStyle: { ... } }, {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

**UpdateByEntityNames (通过 entityName 批量更新不同类 entity)**
```javascript
await App.Scene.UpdateByEntityNames([
        { entityName: 'name01', poiStyle: { ... } },
        { entityName: 'name02', pathStyle: { ... } }
    ], {
    "calculateCoordZ": {   // 坐标类型及坐标高度; [可选] 最高优先级
        "coordZRef": "surface",   // surface: 表面;  ground: 地面;  altitude: 海拔
        "coordZOffset": 50   // 高度(单位:米)
    }
});
```

---

### 显隐与变换 (Visibility & Transform)

**SetVisibleByObjects (批量显隐 entity)**
```javascript
await App.Scene.SetVisibleByObjects([obj, obj, ...], false);
```

**SetVisible (批量显隐 entity)**
```javascript
await App.Scene.SetVisible([obj, obj, ...], false);
```

**SetLocation (多个对象移动到同一个位置)**
```javascript
await App.Scene.SetLocation([obj, obj, ...], { x: 121.50796384, y: 31.23267352, z: 50 });
```

**SetLocations (多个对象移动到不同位置)**
```javascript
await App.Scene.SetLocations([
    { object: obj1, location: { x: 121.50796384, y: 31.23267352, z: 50 } },
    { object: obj2, location: { x: 121.52796384, y: 31.25267352, z: 50 } },
]);
```

**SetRotator (多个对象旋转到同一角度)**
```javascript
await App.Scene.SetRotator([obj, obj, ...], { pitch: 70, yaw: 20, roll: 80 });
```

**SetRotators (多个对象旋转到不同角度)**
```javascript
await App.Scene.SetRotators([
    { object: obj1, rotator: { pitch: 70, yaw: 20, roll: 80 } }
    { object: obj2, rotator: { pitch: 50, yaw: 30, roll: 70 } }
]);
```

**SetScale3D (多个对象缩放相同倍数)**
```javascript
await App.Scene.SetScale3D([obj, obj, ...], { x: 10, y: 50, z: 50 });
```

**SetScale3Ds (多个对象缩放不同倍数)**
```javascript
await App.Scene.SetScale3Ds([
    { object: obj, scale3d: { x: 10, y: 50, z: 50 } }
]);
```

---

### 其他操作 (Others)

**SetLocked (多个对象同时锁定解锁)**
```javascript
await App.Scene.SetLocked([obj, obj, ...], false);
```

**GetBound (获取对象的 bounding box 数据; 实体 box 范围)**
```javascript
await App.Scene.GetBound([obj, obj, obj]);
```

#### 返回:
```javascript
{
    "success": true,
    "message": "",
    "result": {
        "entitiesBound": {  //Cartesian 笛卡尔坐标
            "min": [
                575.0857058653336,
                583.5574901356209,
                11.27789306640625
            ],
            "max": [
                1730.7478152403335,
                -1138.2877247081292,
                601.21044921875
            ],
            "isValid": 1
        }
    }
}
```