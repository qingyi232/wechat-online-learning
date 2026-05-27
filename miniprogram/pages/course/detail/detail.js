const { get, post } = require('../../../utils/request')
const app = getApp()

Page({
  data: {
    course: null,
    teacher: null,
    evaluations: [],
    hasPurchased: false,
    loading: true
  },

  onLoad(options) {
    if (options.id) {
      this.loadDetail(options.id)
    }
  },

  async loadDetail(id) {
    try {
      const data = await get(`/api/course/${id}`)
      this.setData({
        course: data.course,
        teacher: data.teacher,
        evaluations: data.evaluations || [],
        loading: false
      })
      this.checkPurchase(id)
    } catch (e) {
      this.setData({ loading: false })
      wx.showToast({ title: '加载失败', icon: 'none' })
    }
  },

  async checkPurchase(courseId) {
    try {
      const courses = await get('/api/course/my')
      const purchased = (courses || []).some(c => c.id === parseInt(courseId))
      this.setData({ hasPurchased: purchased })
    } catch (e) {}
  },

  async handleEnroll() {
    if (!app.globalData.token) {
      wx.showToast({ title: '请先登录', icon: 'none' })
      return
    }
    try {
      await post(`/api/course/enroll/${this.data.course.id}`)
      wx.showToast({ title: '报名成功', icon: 'success' })
      this.setData({ hasPurchased: true })
    } catch (e) {
      wx.showToast({ title: e.message || '操作失败', icon: 'none' })
    }
  },

  handlePlay() {
    const course = this.data.course
    if (course.courseType === 1) {
      wx.showToast({ title: '直播间即将开启', icon: 'none' })
    } else if (course.url) {
      wx.previewMedia({
        sources: [{ url: course.url, type: 'video' }],
        current: 0,
        fail: () => {
          wx.showToast({ title: '即将开始学习', icon: 'success' })
        }
      })
    } else {
      wx.showToast({ title: '即将开始学习', icon: 'success' })
    }
  },

  onShareAppMessage() {
    const course = this.data.course
    return {
      title: course.name,
      path: `/pages/course/detail/detail?id=${course.id}`,
      imageUrl: course.backgroundPicture
    }
  }
})
