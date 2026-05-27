import React, { useEffect, useState } from 'react';
import { Row, Col, Card, Statistic, Typography, Table, Tag, List, Avatar } from 'antd';
import { UserOutlined, BookOutlined, ShoppingCartOutlined, CommentOutlined, TeamOutlined, CloudOutlined } from '@ant-design/icons';
import api from '../utils/api';

export default function Dashboard() {
  const [stats, setStats] = useState({});
  const [recentCourses, setRecentCourses] = useState([]);
  const [recentOrders, setRecentOrders] = useState([]);
  const [recentPosts, setRecentPosts] = useState([]);

  useEffect(() => {
    api.get('/api/admin/dashboard').then(setStats).catch(console.error);
    api.get('/api/admin/courses', { params: { page: 0, size: 5 } }).then(data => {
      setRecentCourses((data?.content || data || []).slice(0, 5));
    }).catch(console.error);
    api.get('/api/admin/orders').then(data => {
      setRecentOrders((data || []).slice(0, 5));
    }).catch(console.error);
    api.get('/api/forum/posts', { params: { page: 0, size: 5 } }).then(data => {
      setRecentPosts(data?.content || []);
    }).catch(console.error);
  }, []);

  const statCards = [
    { title: '注册用户', value: stats.userCount, icon: <UserOutlined />, color: '#2DB57B', bg: '#E8F8F0' },
    { title: '课程总数', value: stats.courseCount, icon: <BookOutlined />, color: '#3B82F6', bg: '#EFF6FF' },
    { title: '已上架课程', value: stats.onlineCourseCount, icon: <CloudOutlined />, color: '#F59E0B', bg: '#FFFBEB' },
    { title: '教师数量', value: stats.teacherCount, icon: <TeamOutlined />, color: '#8B5CF6', bg: '#F5F3FF' },
    { title: '订单总数', value: stats.orderCount, icon: <ShoppingCartOutlined />, color: '#EC4899', bg: '#FDF2F8' },
    { title: '帖子总数', value: stats.postCount, icon: <CommentOutlined />, color: '#06B6D4', bg: '#ECFEFF' },
  ];

  const courseColumns = [
    { title: '课程名称', dataIndex: 'name', ellipsis: true },
    { title: '类型', dataIndex: 'courseType', width: 70, render: v => <Tag color={v === 1 ? 'orange' : 'blue'}>{v === 1 ? '直播' : '录播'}</Tag> },
    { title: '学生数', dataIndex: 'studentCount', width: 70 },
    { title: '浏览', dataIndex: 'viewCount', width: 70 },
    { title: '状态', dataIndex: 'status', width: 70, render: v => <Tag color={v === 1 ? 'success' : 'default'}>{v === 1 ? '上架' : '下架'}</Tag> },
  ];

  const orderColumns = [
    { title: '订单ID', dataIndex: 'id', width: 70 },
    { title: '课程ID', dataIndex: 'courseId', width: 70 },
    { title: '用户ID', dataIndex: 'userId', width: 70 },
    { title: '金额', dataIndex: 'price', width: 70, render: v => v > 0 ? `¥${v}` : '免费' },
    { title: '状态', dataIndex: 'payStatus', width: 80, render: v => <Tag color={v === 1 ? 'success' : 'warning'}>{v === 1 ? '已支付' : '未支付'}</Tag> },
  ];

  return (
    <div>
      <Typography.Title level={4}>数据概览</Typography.Title>
      <Row gutter={[16, 16]}>
        {statCards.map((c, i) => (
          <Col xs={24} sm={12} md={8} key={i}>
            <Card hoverable style={{ borderRadius: 12, background: c.bg, border: 'none' }}>
              <Statistic title={<span style={{ color: '#666' }}>{c.title}</span>} value={c.value || 0}
                         prefix={React.cloneElement(c.icon, { style: { color: c.color, fontSize: 24 } })}
                         valueStyle={{ color: c.color, fontWeight: 600 }} />
            </Card>
          </Col>
        ))}
      </Row>

      <Row gutter={16} style={{ marginTop: 24 }}>
        <Col xs={24} md={14}>
          <Card title="最新课程" size="small" style={{ borderRadius: 12 }}>
            <Table columns={courseColumns} dataSource={recentCourses} rowKey="id"
                   size="small" pagination={false} />
          </Card>
        </Col>
        <Col xs={24} md={10}>
          <Card title="最近订单" size="small" style={{ borderRadius: 12 }}>
            <Table columns={orderColumns} dataSource={recentOrders} rowKey="id"
                   size="small" pagination={false} />
          </Card>
        </Col>
      </Row>

      <Row style={{ marginTop: 16 }}>
        <Col span={24}>
          <Card title="最新论坛帖子" size="small" style={{ borderRadius: 12 }}>
            <List dataSource={recentPosts} renderItem={item => (
              <List.Item>
                <List.Item.Meta
                  avatar={<Avatar src={item.userAvatar} />}
                  title={<span style={{ fontWeight: 500 }}>{item.title}</span>}
                  description={
                    <span>
                      {item.userNickname} · 👁 {item.viewCount}浏览 ·
                      <Tag color="processing" style={{ marginLeft: 8 }}>
                        {item.type === 1 ? '技术交流' : item.type === 2 ? '考研分享' : '学习心得'}
                      </Tag>
                    </span>
                  }
                />
              </List.Item>
            )} />
          </Card>
        </Col>
      </Row>
    </div>
  );
}
