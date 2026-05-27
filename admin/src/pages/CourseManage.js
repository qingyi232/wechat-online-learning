import React, { useEffect, useState } from 'react';
import { Table, Button, Tag, Space, Modal, Form, Input, Select, InputNumber, message, Image, Typography } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import api from '../utils/api';

export default function CourseManage() {
  const [courses, setCourses] = useState([]);
  const [categories, setCategories] = useState([]);
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [modalOpen, setModalOpen] = useState(false);
  const [editingCourse, setEditingCourse] = useState(null);
  const [form] = Form.useForm();

  useEffect(() => { loadData(); }, []);

  const loadData = async () => {
    setLoading(true);
    try {
      const [c, cat, t] = await Promise.all([
        api.get('/api/admin/courses'),
        api.get('/api/admin/categories'),
        api.get('/api/admin/teachers')
      ]);
      setCourses(c.content || c || []);
      setCategories(cat || []);
      setTeachers(t || []);
    } catch (e) { console.error(e); }
    setLoading(false);
  };

  const handleSave = async (values) => {
    try {
      if (editingCourse) {
        await api.put(`/api/admin/course/${editingCourse.id}`, values);
        message.success('更新成功');
      } else {
        await api.post('/api/admin/course', values);
        message.success('创建成功');
      }
      setModalOpen(false);
      form.resetFields();
      loadData();
    } catch (e) { message.error('操作失败'); }
  };

  const handleDelete = (id) => {
    Modal.confirm({
      title: '确认删除', content: '删除后不可恢复',
      onOk: async () => {
        await api.delete(`/api/admin/course/${id}`);
        message.success('删除成功');
        loadData();
      }
    });
  };

  const toggleStatus = async (record) => {
    await api.put(`/api/admin/course/${record.id}`, { status: record.status === 1 ? 0 : 1 });
    message.success('状态更新成功');
    loadData();
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '封面', dataIndex: 'backgroundPicture', width: 100,
      render: url => <Image src={url} width={80} height={50} style={{ borderRadius: 4, objectFit: 'cover' }} /> },
    { title: '课程名称', dataIndex: 'name', ellipsis: true },
    { title: '类型', dataIndex: 'courseType', width: 80,
      render: v => <Tag color={v === 1 ? 'orange' : 'blue'}>{v === 1 ? '直播' : '录播'}</Tag> },
    { title: '价格', dataIndex: 'price', width: 80,
      render: (v, r) => r.hasFree === 0 ? <Tag color="green">免费</Tag> : `¥${v}` },
    { title: '学生数', dataIndex: 'studentCount', width: 80 },
    { title: '状态', dataIndex: 'status', width: 80,
      render: v => <Tag color={v === 1 ? 'success' : 'default'}>{v === 1 ? '上架' : '下架'}</Tag> },
    { title: '操作', width: 200, render: (_, r) => (
      <Space>
        <Button size="small" onClick={() => { setEditingCourse(r); form.setFieldsValue(r); setModalOpen(true); }}>编辑</Button>
        <Button size="small" onClick={() => toggleStatus(r)}>{r.status === 1 ? '下架' : '上架'}</Button>
        <Button size="small" danger onClick={() => handleDelete(r.id)}>删除</Button>
      </Space>
    )},
  ];

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <Typography.Title level={4} style={{ margin: 0 }}>课程管理</Typography.Title>
        <Button type="primary" icon={<PlusOutlined />}
                onClick={() => { setEditingCourse(null); form.resetFields(); setModalOpen(true); }}>新增课程</Button>
      </div>
      <Table columns={columns} dataSource={courses} rowKey="id" loading={loading} size="middle" />

      <Modal title={editingCourse ? '编辑课程' : '新增课程'} open={modalOpen}
             onCancel={() => setModalOpen(false)} onOk={() => form.submit()} width={600}>
        <Form form={form} layout="vertical" onFinish={handleSave}>
          <Form.Item name="name" label="课程名称" rules={[{ required: true }]}><Input /></Form.Item>
          <Form.Item name="description" label="课程描述"><Input.TextArea rows={3} /></Form.Item>
          <Form.Item name="backgroundPicture" label="封面图片URL"><Input /></Form.Item>
          <Form.Item name="categoryId" label="分类">
            <Select options={categories.map(c => ({ value: c.id, label: c.name }))} />
          </Form.Item>
          <Form.Item name="teacherId" label="讲师">
            <Select options={teachers.map(t => ({ value: t.id, label: t.name }))} />
          </Form.Item>
          <Form.Item name="courseType" label="类型">
            <Select options={[{ value: 0, label: '录播课' }, { value: 1, label: '直播课' }]} />
          </Form.Item>
          <Form.Item name="hasFree" label="是否免费">
            <Select options={[{ value: 0, label: '免费' }, { value: 1, label: '付费' }]} />
          </Form.Item>
          <Form.Item name="price" label="价格"><InputNumber min={0} style={{ width: '100%' }} /></Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
