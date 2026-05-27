const { get, post } = require('../../utils/request')
const app = getApp()

Page({
  data: {
    courses: [],
    categories: [],
    banners: [
      { id: 1, image: 'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=800&h=400&fit=crop', title: '学无止境，知识改变命运' },
      { id: 2, image: 'https://images.unsplash.com/photo-1501504905252-473c47e087f8?w=800&h=400&fit=crop', title: '名师直播课 限时免费' },
      { id: 3, image: 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800&h=400&fit=crop', title: '考研冲刺 助你上岸' }
    ],
    loading: true,
    userInfo: null,
    page: 0,
    hasMore: true
  },

  onLoad() {
    this.loadCategories()
    this.loadCourses()
    this.checkLogin()
  },

  onShow() {
    this.checkLogin()
  },

  checkLogin() {
    const userInfo = app.globalData.userInfo || wx.getStorageSync('userInfo')
    if (userInfo) {
      this.setData({ userInfo })
    }
  },

  async loadCategories() {
    try {
      const data = await get('/api/course/category')
      this.setData({ categories: data || [] })
    } catch (e) { console.error(e) }
  },

  async loadCourses() {
    try {
      const data = await get('/api/course/list', { page: this.data.page, size: 10 })
      const courses = data.content || []
      this.setData({
        courses: this.data.page === 0 ? courses : [...this.data.courses, ...courses],
        hasMore: this.data.page < data.totalPages - 1,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false })
      console.error(e)
    }
  },

  onReachBottom() {
    if (this.data.hasMore) {
      this.setData({ page: this.data.page + 1 })
      this.loadCourses()
    }
  },

  onPullDownRefresh() {
    this.setData({ page: 0, hasMore: true })
    this.loadCourses().then(() => wx.stopPullDownRefresh())
  },

  goToDetail(e) {
    const id = e.currentTarget.dataset.id
    wx.navigateTo({ url: `/pages/course/detail/detail?id=${id}` })
  },

  goToCategory(e) {
    const id = e.currentTarget.dataset.id
    wx.switchTab({ url: '/pages/course/list/list' })
  },

  handleLogin() {
    wx.getUserProfile({
      desc: '用于完善用户资料',
      success: (res) => {
        const { nickName, avatarUrl } = res.userInfo
        post('/api/user/wxLogin', {
          openid: 'wx_' + Date.now(),
          nickname: nickName,
          avatar: avatarUrl
        }).then(data => {
          app.globalData.token = data.token
          app.globalData.userInfo = data.userInfo
          wx.setStorageSync('token', data.token)
          wx.setStorageSync('userInfo', data.userInfo)
          this.setData({ userInfo: data.userInfo })
          wx.showToast({ title: '登录成功', icon: 'success' })
        })
      }
    })
  }
})
