const { get, post } = require('../../../utils/request')

Page({
  data: {
    posts: [],
    page: 0,
    hasMore: true,
    loading: true,
    types: [
      { id: null, name: '全部' },
      { id: 1, name: '技术交流' },
      { id: 2, name: '考研分享' },
      { id: 3, name: '学习心得' }
    ],
    currentType: null
  },

  onLoad() {
    this.loadPosts()
  },

  onShow() {
    this.setData({ page: 0, posts: [] })
    this.loadPosts()
  },

  async loadPosts() {
    try {
      const params = { page: this.data.page, size: 10 }
      if (this.data.currentType) params.type = this.data.currentType
      const data = await get('/api/forum/posts', params)
      const posts = data.content || []
      this.setData({
        posts: this.data.page === 0 ? posts : [...this.data.posts, ...posts],
        hasMore: this.data.page < data.totalPages - 1,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false })
    }
  },

  selectType(e) {
    const type = e.currentTarget.dataset.id
    this.setData({ currentType: type === 'null' ? null : parseInt(type), page: 0, posts: [] })
    this.loadPosts()
  },

  goToDetail(e) {
    wx.navigateTo({ url: `/pages/forum/detail/detail?id=${e.currentTarget.dataset.id}` })
  },

  goToCreate() {
    wx.showModal({
      title: '发布帖子',
      editable: true,
      placeholderText: '请输入帖子标题',
      success: (res) => {
        if (res.confirm && res.content) {
          wx.showModal({
            title: '帖子内容',
            editable: true,
            placeholderText: '请输入帖子内容',
            success: async (res2) => {
              if (res2.confirm && res2.content) {
                try {
                  await post('/api/forum/post', {
                    title: res.content,
                    content: res2.content,
                    type: 1
                  })
                  wx.showToast({ title: '发布成功', icon: 'success' })
                  this.setData({ page: 0, posts: [] })
                  this.loadPosts()
                } catch (e) {
                  wx.showToast({ title: '请先登录', icon: 'none' })
                }
              }
            }
          })
        }
      }
    })
  },

  onReachBottom() {
    if (this.data.hasMore) {
      this.setData({ page: this.data.page + 1 })
      this.loadPosts()
    }
  }
})
