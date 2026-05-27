const { get } = require('../../../utils/request')

Page({
  data: {
    courses: [],
    categories: [],
    currentCategory: null,
    keyword: '',
    page: 0,
    hasMore: true,
    loading: false
  },

  onLoad() {
    this.loadCategories()
    this.loadCourses()
  },

  async loadCategories() {
    try {
      const data = await get('/api/course/category')
      this.setData({ categories: [{ id: null, name: '全部' }, ...(data || [])] })
    } catch (e) { console.error(e) }
  },

  async loadCourses() {
    if (this.data.loading) return
    this.setData({ loading: true })
    try {
      const params = { page: this.data.page, size: 10 }
      if (this.data.currentCategory) params.categoryId = this.data.currentCategory
      if (this.data.keyword) params.keyword = this.data.keyword
      const data = await get('/api/course/list', params)
      const courses = data.content || []
      this.setData({
        courses: this.data.page === 0 ? courses : [...this.data.courses, ...courses],
        hasMore: this.data.page < data.totalPages - 1,
        loading: false
      })
    } catch (e) {
      this.setData({ loading: false })
    }
  },

  selectCategory(e) {
    const id = e.currentTarget.dataset.id
    this.setData({ currentCategory: id === 'null' ? null : parseInt(id), page: 0, courses: [] })
    this.loadCourses()
  },

  onSearchInput(e) {
    this.setData({ keyword: e.detail.value })
  },

  onSearch() {
    this.setData({ page: 0, courses: [] })
    this.loadCourses()
  },

  goToDetail(e) {
    wx.navigateTo({ url: `/pages/course/detail/detail?id=${e.currentTarget.dataset.id}` })
  },

  onReachBottom() {
    if (this.data.hasMore) {
      this.setData({ page: this.data.page + 1 })
      this.loadCourses()
    }
  }
})
