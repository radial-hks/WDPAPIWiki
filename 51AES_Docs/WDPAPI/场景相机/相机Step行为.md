# 相机Step行为

### 相机Step移动

```javascript
const res = await App.CameraControl.CameraStepMove({
  moveDirection: "E_Forward", // 移动方向
  step: 0.5, //速度的倍率 -1 ~ 1
  bContinuous: true, //是否连续
});

console.log(res);
```

`moveDirection` 的可用选项:
- `E_Forward`: 前
- `E_Backward`: 后
- `E_Left`: 左
- `E_Right`: 右
- `E_Up`: 上
- `E_Down`: 下

##### 参数:

| 参数            | 类型    | 必填 | 取值范围      | 备注                                    |
| --------------- | ------- | ---- | ------------- | --------------------------------------- |
| `moveDirection` | string  | ✅   | `E_Forward`   | 前                                      |
|                 |         |      | `E_Backward`  | 后                                      |
|                 |         |      | `E_Left`      | 左                                      |
|                 |         |      | `E_Right`     | 右                                      |
|                 |         |      | `E_Up`        | 上                                      |
|                 |         |      | `E_Down`      | 下                                      |
| `step`          | number  | ✅   | `[-1, 1]`     | 速度的倍率                              |
| `bContinuous`   | boolean | ✅   | `true`, `false` | 是否连续                                |  
  
### 相机Step旋转

```javascript
const res = await App.CameraControl.CameraStepRotate({
  rotateDirection: 'E_Pitch', //E_Pitch: 俯仰角, E_Yaw: 偏航角
  step: 0.5, //速度的倍率 -1 ~ 1
  bContinuous: true //是否连续
});

console.log(res);
```

##### 参数:

| 参数              | 类型    | 必填 | 取值范围        | 备注                           |
| ----------------- | ------- | ---- | --------------- | ------------------------------ |
| `rotateDirection` | string  | ✅   | `E_Pitch`, `E_Yaw` | `E_Pitch`: 俯仰角, `E_Yaw`: 偏航角 |
| `step`            | number  | ✅   | `[-1, 1]`       | 速度的倍率                     |
| `bContinuous`     | boolean | ✅   | `true`, `false`   | 是否连续                       |  
  
### 相机Step缩放

```javascript
const res = await App.CameraControl.CameraStepZoom({
  step: 0.5, //速度的倍率 -1 ~ 1
  bContinuous: true //是否连续
});

console.log(res);
```

##### 参数:

| 参数          | 类型    | 必填 | 取值范围      | 备注                               |
| ------------- | ------- | ---- | ------------- | ---------------------------------- |
| `step`        | number  | ✅   | `[-1, 1]`     | 速度的倍率 (正数放大视野, 负数缩小视野) |
| `bContinuous` | boolean | ✅   | `true`, `false` | 是否连续                           |  
  
### 停止移动、旋转、缩放

```javascript
await App.CameraControl.StopCameraStepUpdate();
```
