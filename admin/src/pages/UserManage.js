import React, { useEffect, useState } from 'react';
import { Table, Tag, Button, Space, Modal, Select, message, Avatar, Typography } from 'antd';
import api from '../utils/api';

const roleMap = { 0: { text: '学生', color: 'blue' }, 1: { text: '教师', color: 'green' }, 2: { text: '管理员', color: 'red' } };

export default function UserManage() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { loadUsers(); }, []);

  const loadUsers = async () => {
    setLoading(true);
    const data = await api.get('/api/admin/users');
    setUsers(data || []);
    setLoading(false);
  };

  const changeRole = (id, role) => {
    Modal.confirm({
      title: '修改角色', content: `确认将该用户角色修改为"${roleMap[role].text}"？`,
      onOk: async () => {
        await api.put(`/api/admin/user/${id}/role`, { role });
        message.success('角色修改成功');
        loadUsers();
      }
    });
  };

  const deleteUser = (id) => {
    Modal.confirm({
      title: '删除用户', content: '确认删除该用户？',
      onOk: async () => {
        await api.delete(`/api/admin/user/${id}`);
        message.success('删除成功');
        loadUsers();
      }
    });
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '头像', dataIndex: 'avatar', width: 60, render: v => <Avatar src={v} size="small" /> },
    { title: '昵称', dataIndex: 'nickname' },
    { title: '用户名', dataIndex: 'name' },
    { title: '手机号', dataIndex: 'mobile' },
    { title: '性别', dataIndex: 'gender', width: 60 },
    { title: '城市', render: (_, r) => `${r.province || ''}${r.city || ''}` },
    { title: '角色', dataIndex: 'role', width: 100,
      render: v => <Tag color={roleMap[v]?.color}>{roleMap[v]?.text}</Tag> },
    { title: '操作', width: 200, render: (_, r) => (
      <Space>
        <Select size="small" value={r.role} style={{ width: 90 }}
                onChange={v => changeRole(r.id, v)}
                options={[{ value: 0, label: '学生' }, { value: 1, label: '教师' }, { value: 2, label: '管理员' }]} />
        <Button size="small" danger onClick={() => deleteUser(r.id)}>删除</Button>
      </Space>
    )},
  ];

  return (
    <div>
      <Typography.Title level={4}>用户管理</Typography.Title>
      <Table columns={columns} dataSource={users} rowKey="id" loading={loading} size="middle" />
    </div>
  );
}
