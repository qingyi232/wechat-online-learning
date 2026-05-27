import React, { useState } from 'react';
import { Card, Form, Input, Button, Typography, message } from 'antd';
import { UserOutlined, LockOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import api from '../utils/api';

export default function Login() {
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const onFinish = async (values) => {
    setLoading(true);
    try {
      const data = await api.post('/api/user/login', values);
      if (data.userInfo.role < 1) {
        message.error('该账号无管理权限');
        setLoading(false);
        return;
      }
      localStorage.setItem('admin_token', data.token);
      localStorage.setItem('admin_user', JSON.stringify(data.userInfo));
      message.success('登录成功');
      navigate('/');
    } catch (e) {
      message.error(e.message || '登录失败');
    }
    setLoading(false);
  };

  return (
    <div style={{
      minHeight: '100vh',
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      background: 'linear-gradient(135deg, #E8F8F0 0%, #F5F7FA 100%)'
    }}>
      <Card style={{ width: 420, borderRadius: 16, boxShadow: '0 8px 32px rgba(0,0,0,0.08)' }}>
        <div style={{ textAlign: 'center', marginBottom: 32 }}>
          <Typography.Title level={3} style={{ color: '#2DB57B', margin: 0 }}>
            在线学习平台
          </Typography.Title>
          <Typography.Text type="secondary">管理后台</Typography.Text>
        </div>
        <Form onFinish={onFinish} size="large">
          <Form.Item name="name" rules={[{ required: true, message: '请输入用户名' }]}>
            <Input prefix={<UserOutlined />} placeholder="用户名（admin / teacher1）" />
          </Form.Item>
          <Form.Item name="password" rules={[{ required: true, message: '请输入密码' }]}>
            <Input.Password prefix={<LockOutlined />} placeholder="密码（admin123 / 123456）" />
          </Form.Item>
          <Form.Item>
            <Button type="primary" htmlType="submit" block loading={loading}
                    style={{ height: 44, borderRadius: 8 }}>
              登 录
            </Button>
          </Form.Item>
        </Form>
        <Typography.Text type="secondary" style={{ display: 'block', textAlign: 'center', fontSize: 12 }}>
          管理员: admin / admin123 &nbsp;|&nbsp; 教师: teacher1 / 123456
        </Typography.Text>
      </Card>
    </div>
  );
}
