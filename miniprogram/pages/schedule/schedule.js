const { get } = require('../../utils/request')

Page({
  data: {
    weekNum: 1,
    semester: '2026-1',
    schedules: [],
    todaySchedules: [],
    dayOfWeek: 1,
    weekDays: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
    timeSlots: [
      { label: '1-2节', time: '08:30-10:05' },
      { label: '3-4节', time: '10:15-11:50' },
      { label: '5-6节', time: '14:00-15:35' },
      { label: '7-8节', time: '15:45-17:20' },
      { label: '晚1', time: '19:00-20:35' },
      { label: '晚2', time: '20:45-21:30' }
    ],
    colors: ['#2DB57B', '#3B82F6', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#06B6D4', '#10B981'],
    selectedDay: 0,
    selectedDayName: '今日',
    daySchedules: [],
    loading: true,
    isEmpty: false
  },

  onLoad() {
    const now = new Date()
    const day = now.getDay()
    const mappedDay = day === 0 ? 7 : day
    this.setData({ dayOfWeek: mappedDay, selectedDay: mappedDay, selectedDayName: '今日' })
    this.calcWeekNum()
    this.loadSchedule()
  },

  onShow() {
    this.loadSchedule()
  },

  calcWeekNum() {
    const semesterStart = new Date('2026-02-23')
    const now = new Date()
    const diff = now - semesterStart
    const week = Math.ceil(diff / (7 * 24 * 60 * 60 * 1000))
    this.setData({ weekNum: Math.max(1, Math.min(week, 18)) })
  },

  async loadSchedule() {
    try {
      const data = await get('/api/schedule/week', {
        weekNum: this.data.weekNum,
        semester: this.data.semester
      })
      const schedules = data || []
      const colorMap = {}
      let colorIdx = 0
      schedules.forEach(s => {
        if (!colorMap[s.courseId]) {
          colorMap[s.courseId] = this.data.colors[colorIdx % this.data.colors.length]
          colorIdx++
        }
        s.color = colorMap[s.courseId]
        s.slotIndex = this.getSlotIndex(s.startTime)
      })
      this.setData({
        schedules,
        isEmpty: schedules.length === 0,
        loading: false
      })
      this.updateDaySchedules()
    } catch (e) {
      this.setData({ loading: false, isEmpty: true })
    }
  },

  selectDay(e) {
    const day = e.currentTarget.dataset.day
    const names = ['', '周一', '周二', '周三', '周四', '周五', '周六', '周日']
    if (this.data.selectedDay === day) {
      this.setData({ selectedDay: 0, selectedDayName: '全部', daySchedules: [] })
    } else {
      this.setData({ selectedDay: day, selectedDayName: names[day] })
      this.updateDaySchedules()
    }
  },

  updateDaySchedules() {
    const day = this.data.selectedDay
    if (day === 0) {
      this.setData({ daySchedules: [] })
      return
    }
    const dayList = this.data.schedules
      .filter(s => s.dayOfWeek === day)
      .sort((a, b) => (a.startTime || '').localeCompare(b.startTime || ''))
    this.setData({ daySchedules: dayList })
  },

  getSlotIndex(time) {
    const slots = ['08:30', '10:15', '14:00', '15:45', '19:00', '20:45']
    for (let i = 0; i < slots.length; i++) {
      if (time <= slots[i]) return i
    }
    return 5
  },

  getScheduleAt(day, slotIdx) {
    return this.data.schedules.find(s => s.dayOfWeek === day && s.slotIndex === slotIdx)
  },

  prevWeek() {
    if (this.data.weekNum > 1) {
      this.setData({ weekNum: this.data.weekNum - 1 })
      this.loadSchedule()
    }
  },

  nextWeek() {
    if (this.data.weekNum < 18) {
      this.setData({ weekNum: this.data.weekNum + 1 })
      this.loadSchedule()
    }
  },

  goToCourse(e) {
    const id = e.currentTarget.dataset.id
    if (id) {
      wx.navigateTo({ url: `/pages/course/detail/detail?id=${id}` })
    }
  }
})
