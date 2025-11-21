# Eid通用行为

### 通过Eid获取实体

```javascript
// 鼠标点击场景内实体, 会收到返回的实体Eid
 
const res= await App.Scene.GetByEids(["-91513143085896763520","-91513143077246328320"]);
console.log(res);

const obj = res.result[0]; // 其中某个对象
console.log(await obj.Get()); // 获取此实体信息
```
    

##### 返回:

```javascript
{
    success: true,
    message: '',
    result: [obj, ...]
}
```

### 通过[Eids]删除实体

```javascript
注：目前不支持ProjectModel和ProjectInstance
const Eids = [
  '-9151314316185345952',
  '-9151314316965221260',
  '-9151314316350575262'
];
const res = await App.Scene.ClearByEids(Eids);
console.log(res);
```
    
