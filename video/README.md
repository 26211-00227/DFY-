# 鲸渡星门 · 60 秒巡航

七个分段合起来就是原始 MP4，画面和声音均未重新编码。

在 Windows 上，回到仓库首页，点 **Code → Download ZIP**，解压整个压缩包。在 video 文件夹里双击 **restore.cmd**，脚本会在同一目录生成 **whale-cruise-60s.mp4**，核对文件指纹后打开视频。请保留全部七个分段。

也可以在 video 文件夹里用 macOS 或 Linux 终端手动合并。

```sh
cat part0[0-6] > whale-cruise-60s.mp4
```

原文件共 50,352,642 字节，SHA-256 为 `1180486279ad88ad3e7c249a426e471a8e543d6c3c2283c89cb8a09f2023a95f`。
