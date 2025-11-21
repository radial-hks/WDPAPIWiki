# Geometry

### Geometry GIS坐标: point 单点实体
    
    
    const object = new App.Poi({
      "location": [121.46434372, 31.23499129, 200],
      "poiStyle": { ... }
    })

##### 参数描述

参数 | 类型 | 必填 | 备注  
---|---|---|---  
location | array | ✅ | 格式: [lng, lat, coordz]; coordz: 海拔高度  
poiStyle | JSON | ✅ | JSON 数据  
  
### Geometry GIS坐标: polyline 多点实体
    
    
    const object = new App.Path({
        "polyline": {
            "coordinates": [
                [121.49968476, 31.24861346, 44],
                [121.49956979, 31.25093239, 96],
                [121.47613890, 31.23725069, 39]
            ]
        },
        "pathStyle": { ... }
    });​

##### 参数描述

参数 | 类型 | 必填 | 备注  
---|---|---|---  
polyline | coordinates | array | ✅ | 坐标位置,格式[[lng, lat, coordz],[[lng, lat, coordz],....]  
pathStyle | JSON | ✅ | JSON 数据  
  
### Geometry GIS坐标: polygon2D 多点实体
    
    
    const object= new App.Range({
        "polygon2D": {
            "coordinates": [
                [  //外环坐标数据
                    [121.44988564758069, 31.250519581243555],
                    [121.44931229954645, 31.237062463089813],
                    [121.47069915607464, 31.23800903013435],
                    [121.46964214200186, 31.251854247249092]
                ],
                [  //内环坐标数据
                    [121.45523929837454, 31.247795686070997],
                    [121.45496451671893, 31.240059486959915],
                    [121.46707798490596, 31.24170746459223]
                ]
            ]
        },
        "rangeStyle": { ... }
    })

##### 参数描述

参数 | 类型 | 必填 | 备注  
---|---|---|---  
polyline | coordinates | array | ✅ |  坐标，格式中第一个数组为外环，后续为内环： [      [[lng,lat],[lng,lat],....],      [[lng,lat],[lng,lat],....],      .... ]  
rangeStyle | JSON | ✅ | JSON 数据  
  
### Geometry GIS坐标: points 多点实体
    
    
    const object = new App.HeatMap({
        "points": {
            "features": [
                { "point": [121.49656333, 31.22702479, 49], "value": 89 },
                { "point": [121.46434372, 31.23499129, 60], "value": 62 },
                { "point": [121.49099537, 31.23099794, 22], "value": 54 }
            ]
        },
        "heatMapStyle": { ... }
    });

##### 参数描述

参数 | 类型 | 必填 | 备注  
---|---|---|---  
points.features | point | array | ✅ | [lng,lat,coordz]  
value | number | ✅ | 需要在"mappingValueRange"定义的区间内  
heatMapStyle | JSON | ✅ | JSON 数据
