# 数据容器文件

import scrapy

class SpiderItem(scrapy.Item):
    pass

class DianyingxinxiItem(scrapy.Item):
    # 名称
    title = scrapy.Field()
    # 年代
    year = scrapy.Field()
    # 图片
    picture = scrapy.Field()
    # 影片信息
    ypxx = scrapy.Field()
    # 评分
    pingfen = scrapy.Field()
    # 评价数
    pjs = scrapy.Field()
    # 五星数
    wxs = scrapy.Field()
    # 标签
    tags = scrapy.Field()
    # 评论内容
    plnr = scrapy.Field()
    # 评论人
    uname = scrapy.Field()
    # 详情地址
    xqdz = scrapy.Field()

