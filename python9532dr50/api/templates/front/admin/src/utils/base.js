const base = {
    get() {
        return {
            url : "http://localhost:8080/python9532dr50/",
            name: "python9532dr50",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "电影数据分析及可视化系统建设"
        } 
    }
}
export default base
