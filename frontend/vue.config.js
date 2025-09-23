module.exports = {
  transpileDependencies: [],
  lintOnSave: false, // 暂时禁用 ESLint
  devServer: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
}
