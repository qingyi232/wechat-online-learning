const { get, post } = require('../../../utils/request')

Page({
  data: { post: null, replies: [], replyContent: '', loading: true },

  onLoad(options) {
    if (options.id) this.loadPost(options.id)
  },

  async loadPost(id) {
    try {
      const data = await get(`/api/forum/post/${id}`)
      this.setData({ post: data.post, replies: data.replies || [], loading: false })
    } catch (e) { this.setData({ loading: false }) }
  },

  onReplyInput(e) {
    this.setData({ replyContent: e.detail.value })
  },

  async sendReply() {
    if (!this.data.replyContent.trim()) return
    try {
      await post('/api/forum/reply', {
        themeId: this.data.post.id,
        content: this.data.replyContent,
        fatherId: 0
      })
      wx.showToast({ title: '回复成功', icon: 'success' })
      this.setData({ replyContent: '' })
      this.loadPost(this.data.post.id)
    } catch (e) {
      wx.showToast({ title: '请先登录', icon: 'none' })
    }
  }
})
