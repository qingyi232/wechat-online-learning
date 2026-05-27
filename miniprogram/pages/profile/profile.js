const { get, post } = require('../../utils/request')
const app = getApp()

Page({
  data: {
    userInfo: null,
    myCourses: [],
    myOrders: [],
    myPosts: [],
    isLoggedIn: false,
    showOrders: false,
    showPosts: false,
    menuItems: [
      { icon: '📋', title: '我的订单', key: 'orders', badge: '' },
      { icon: '💬', title: '我的帖子', key: 'posts', badge: '' },
      { icon: '🎫', title: '我的优惠券', key: 'coupons', badge: '' },
      { icon: '⚙️', title: '个人设置', key: 'settings', badge: '' }
    ]
  },

  onLoad() {
    this.checkLogin()
  },

  onShow() {
    this.checkLogin()
  },

  checkLogin() {
    const token = wx.getStorageSync('token')
    const userInfo = wx.getStorageSync('userInfo')
    if (token && userInfo) {
      this.setData({ userInfo, isLoggedIn: true })
      this.loadMyCourses()
      this.loadMyOrders()
      this.loadMyPosts()
    }
  },

  async loadMyCourses() {
    try {
      const courses = await get('/api/course/my')
      this.setData({ myCourses: courses || [] })
    } catch (e) { console.error(e) }
  },

  async loadMyOrders() {
    try {
      const orders = await get('/api/order/my')
      const items = this.data.menuItems.slice()
      items[0].badge = `${(orders || []).length}`
      this.setData({ myOrders: orders || [], menuItems: items })
    } catch (e) { console.error(e) }
  },

  async loadMyPosts() {
    try {
      const posts = await get('/api/forum/my')
      const items = this.data.menuItems.slice()
      items[1].badge = `${(posts || []).length}`
      this.setData({ myPosts: posts || [], menuItems: items })
    } catch (e) { console.error(e) }
  },

  handleLogin() {
    post('/api/user/wxLogin', {
      openid: 'student1_openid',
      nickname: '陈小明',
      avatar: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100'
    }).then(data => {
      app.globalData.token = data.token
      app.globalData.userInfo = data.userInfo
      wx.setStorageSync('token', data.token)
      wx.setStorageSync('userInfo', data.userInfo)
      this.setData({ userInfo: data.userInfo, isLoggedIn: true })
      wx.showToast({ title: '登录成功', icon: 'success' })
      this.loadMyCourses()
      this.loadMyOrders()
      this.loadMyPosts()
    }).catch(e => {
      wx.showToast({ title: '登录失败', icon: 'none' })
    })
  },

  handleMenuTap(e) {
    const key = e.currentTarget.dataset.key
    if (!this.data.isLoggedIn) {
      wx.showToast({ title: '请先登录', icon: 'none' })
      return
    }
    switch (key) {
      case 'orders':
        this.setData({ showOrders: !this.data.showOrders, showPosts: false })
        break
      case 'posts':
        this.setData({ showPosts: !this.data.showPosts, showOrders: false })
        break
      case 'coupons':
        wx.showToast({ title: '暂无优惠券', icon: 'none' })
        break
      case 'settings':
        wx.showToast({ title: '个人设置功能开发中', icon: 'none' })
        break
    }
  },

  goToCourse(e) {
    wx.navigateTo({ url: `/pages/course/detail/detail?id=${e.currentTarget.dataset.id}` })
  },

  goToPost(e) {
    wx.navigateTo({ url: `/pages/forum/detail/detail?id=${e.currentTarget.dataset.id}` })
  },

  handleLogout() {
    wx.removeStorageSync('token')
    wx.removeStorageSync('userInfo')
    app.globalData.token = null
    app.globalData.userInfo = null
    this.setData({ userInfo: null, isLoggedIn: false, myCourses: [], myOrders: [], myPosts: [], showOrders: false, showPosts: false })
    wx.showToast({ title: '已退出登录', icon: 'success' })
  }
})
