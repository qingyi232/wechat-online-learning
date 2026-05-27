import React, { useState, useEffect } from 'react';
import { Routes, Route, Navigate, useNavigate, useLocation } from 'react-router-dom';
import { Layout, Menu, Avatar, Dropdown, Typography, message } from 'antd';
import {
  DashboardOutlined, BookOutlined, UserOutlined, CommentOutlined,
  AppstoreOutlined, ScheduleOutlined, LogoutOutlined, SettingOutlined
} from '@ant-design/icons';
import api from './utils/api';
import Dashboard from './pages/Dashboard';
import CourseManage from './pages/CourseManage';
import UserManage from './pages/UserManage';
import ForumManage from './pages/ForumManage';
import CategoryManage from './pages/CategoryManage';
import ScheduleManage from './pages/ScheduleManage';
import Login from './pages/Login';

const { Header, Sider, Content } = Layout;

function AdminLayout() {
  const [collapsed, setCollapsed] = useState(false);
  const [userInfo, setUserInfo] = useState(null);
  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    const info = JSON.parse(localStorage.getItem('admin_user') || 'null');
    if (!info) { navigate('/login'); return; }
    setUserInfo(info);
  }, [navigate]);

  const isAdmin = userInfo?.role === 2;
  const menuItems = [
    { key: '/', icon: <DashboardOutlined />, label: '数据概览' },
    { key: '/courses', icon: <BookOutlined />, label: '课程管理' },
    ...(isAdmin ? [{ key: '/users', icon: <UserOutlined />, label: '用户管理' }] : []),
    ...(isAdmin ? [{ key: '/categories', icon: <AppstoreOutlined />, label: '类目管理' }] : []),
    { key: '/forum', icon: <CommentOutlined />, label: '论坛管理' },
    { key: '/schedules', icon: <ScheduleOutlined />, label: '课表管理' },
  ];

  const handleLogout = () => {
    localStorage.removeItem('admin_token');
    localStorage.removeItem('admin_user');
    message.success('已退出登录');
    navigate('/login');
  };

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider collapsible collapsed={collapsed} onCollapse={setCollapsed}
             style={{ background: '#fff' }}>
        <div style={{ height: 64, display: 'flex', alignItems: 'center', justifyContent: 'center', borderBottom: '1px solid #f0f0f0' }}>
          <Typography.Title level={5} style={{ margin: 0, color: '#2DB57B' }}>
            {collapsed ? '学' : '在线学习平台'}
          </Typography.Title>
        </div>
        <Menu mode="inline" selectedKeys={[location.pathname]}
              items={menuItems} onClick={({ key }) => navigate(key)}
              style={{ borderRight: 0 }} />
      </Sider>
      <Layout>
        <Header style={{ background: '#fff', padding: '0 24px', display: 'flex', justifyContent: 'flex-end', alignItems: 'center', borderBottom: '1px solid #f0f0f0' }}>
          <Dropdown menu={{ items: [
            { key: 'logout', icon: <LogoutOutlined />, label: '退出登录', onClick: handleLogout }
          ]}}>
            <div style={{ cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 8 }}>
              <Avatar src={userInfo?.avatar} icon={<UserOutlined />} />
              <span>{userInfo?.nickname || '管理员'}</span>
            </div>
          </Dropdown>
        </Header>
        <Content style={{ margin: 24, padding: 24, background: '#fff', borderRadius: 8, minHeight: 360 }}>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/courses" element={<CourseManage />} />
            {isAdmin && <Route path="/users" element={<UserManage />} />}
            {isAdmin && <Route path="/categories" element={<CategoryManage />} />}
            <Route path="/forum" element={<ForumManage />} />
            <Route path="/schedules" element={<ScheduleManage />} />
          </Routes>
        </Content>
      </Layout>
    </Layout>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/*" element={<AdminLayout />} />
    </Routes>
  );
}
