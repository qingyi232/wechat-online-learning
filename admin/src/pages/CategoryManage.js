import React, { useEffect, useState } from 'react';
import { Table, Button, Modal, Form, Input, InputNumber, Space, message, Typography } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import api from '../utils/api';

export default function CategoryManage() {
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState(null);
  const [form] = Form.useForm();

  useEffect(() => { load(); }, []);

  const load = async () => {
    setLoading(true);
    const data = await api.get('/api/admin/categories');
    setCategories(data || []);
    setLoading(false);
  };

  const handleSave = async (values) => {
    try {
      if (editing) {
        await api.put(`/api/admin/category/${editing.id}`, values);
      } else {
        await api.post('/api/admin/category', { ...values, parentId: 0 });
      }
      message.success('保存成功');
      setModalOpen(false);
      form.resetFields();
      load();
    } catch (e) { message.error('操作失败'); }
  };

  const handleDelete = (id) => {
    Modal.confirm({
      title: '确认删除', onOk: async () => {
        await api.delete(`/api/admin/category/${id}`);
        message.success('删除成功');
        load();
      }
    });
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '分类名称', dataIndex: 'name' },
    { title: '排序', dataIndex: 'sortOrder', width: 80 },
    { title: '图标', dataIndex: 'icon', width: 80, render: v => v ? <img src={v} alt="" style={{ width: 32 }} /> : '-' },
    { title: '操作', width: 150, render: (_, r) => (
      <Space>
        <Button size="small" onClick={() => { setEditing(r); form.setFieldsValue(r); setModalOpen(true); }}>编辑</Button>
        <Button size="small" danger onClick={() => handleDelete(r.id)}>删除</Button>
      </Space>
    )},
  ];

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <Typography.Title level={4} style={{ margin: 0 }}>类目管理</Typography.Title>
        <Button type="primary" icon={<PlusOutlined />}
                onClick={() => { setEditing(null); form.resetFields(); setModalOpen(true); }}>新增类目</Button>
      </div>
      <Table columns={columns} dataSource={categories} rowKey="id" loading={loading} size="middle" />
      <Modal title={editing ? '编辑类目' : '新增类目'} open={modalOpen}
             onCancel={() => setModalOpen(false)} onOk={() => form.submit()}>
        <Form form={form} layout="vertical" onFinish={handleSave}>
          <Form.Item name="name" label="分类名称" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="sortOrder" label="排序"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
          <Form.Item name="icon" label="图标URL"><Input /></Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
