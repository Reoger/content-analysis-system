# 创建全新的 Notion 数据库指南

## 步骤 1：创建新页面
1. 在 Notion 中创建一个新页面
2. 页面名称：`Content Analysis Database`

## 步骤 2：添加数据库
1. 在新页面中，输入 `/table`
2. 选择 **"Table - Database"**
3. 确保选择的是普通的 **Table** 类型，不是其他类型

## 步骤 3：添加 Integration 连接
1. 点击页面右上角的 **"..."**
2. 选择 **"Add connections"**
3. 勾选 **"Content Analysis System"**

## 步骤 4：添加属性
在新的表格数据库中，点击 **"New property"** 添加以下属性：

1. `Title` (Title 类型，通常默认存在)
2. `Platform` (Select 类型，添加选项: Zhihu, Weibo, Xiaohongshu, Douyin, Wechat, Toutiao)
3. `URL` (URL 类型)
4. `Title Analysis` (Text 类型)
5. `Content Structure` (Text 类型)
6. `Emotional Value` (Multi-select 类型)
7. `Tags` (Multi-select 类型)
8. `Success Score` (Number 类型)
9. `Target Audience` (Text 类型)
10. `Collected At` (Date 类型)

## 步骤 5：获取新数据库的 ID
1. 打开新创建的数据库页面
2. 从浏览器地址栏复制 URL
3. URL 格式：`https://www.notion.so/xxxxxxxxx`
4. 数据库 ID 就是 URL 中的那部分

## 步骤 6：更新配置
1. 编辑 `.env` 文件
2. 更新 `NOTION_DATABASE_ID` 为新数据库的 ID

## 步骤 7：验证
运行：`python3 diagnose_notion.py`
