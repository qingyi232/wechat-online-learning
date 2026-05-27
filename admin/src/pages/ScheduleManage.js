import React, { useEffect, useState } from 'react';
import { Table, Button, Modal, Form, Input, InputNumber, Select, Space, Tag, message, Typography } from 'antd';
import { PlusOutlined } from '@ant-design/icons';
import api from '../utils/api';

const dayNames = ['', '周一', '周二', '周三', '周四', '周五', '周六', '周日'];
const typeNames = { 0: '每周', 1: '单周', 2: '双周' };

export default function ScheduleManage() {
  const [schedules, setSchedules] = useState([]);
  const [courses, setCourses] = useState([]);
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState(null);
  const [form] = Form.useForm();

  useEffect(() => { load(); }, []);

  const load = async () => {
    setLoading(true);
    try {
      const [s, c, t] = await Promise.all([
        api.get('/api/admin/schedules'),
        api.get('/api/admin/courses'),
        api.get('/api/admin/teachers')
      ]);
      setSchedules(s || []);
      setCourses((c?.content || c || []).map(x => ({ value: x.id, label: x.name })));
      setTeachers((t || []).map(x => ({ value: x.id, label: x.name })));
    } catch (e) { console.error(e); }
    setLoading(false);
  };

  const handleSave = async (values) => {
    try {
      if (editing) {
        await api.put(`/api/schedule/update/${editing.id}`, values);
      } else {
        await api.post('/api/schedule/create', { ...values, semester: '2026-1', status: 1, remindBefore: 15 });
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
        await api.delete(`/api/schedule/delete/${id}`);
        message.success('删除成功');
        load();
      }
    });
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '课程', dataIndex: 'courseName', ellipsis: true, render: (v, r) => v || `课程#${r.courseId}` },
    { title: '教师', dataIndex: 'teacherName', width: 80 },
    { title: '星期', dataIndex: 'dayOfWeek', width: 80, render: v => dayNames[v] },
    { title: '开始时间', dataIndex: 'startTime', width: 100 },
    { title: '结束时间', dataIndex: 'endTime', width: 100 },
    { title: '地点', dataIndex: 'location' },
    { title: '周次', width: 100, render: (_, r) => `${r.weekStart}-${r.weekEnd}周` },
    { title: '排课类型', dataIndex: 'scheduleType', width: 80,
      render: v => <Tag>{typeNames[v]}</Tag> },
    { title: '状态', dataIndex: 'status', width: 80,
      render: v => <Tag color={v === 1 ? 'success' : 'default'}>{v === 1 ? '正常' : '停课'}</Tag> },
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
        <Typography.Title level={4} style={{ margin: 0 }}>课表管理</Typography.Title>
        <Button type="primary" icon={<PlusOutlined />}
                onClick={() => { setEditing(null); form.resetFields(); setModalOpen(true); }}>新增课表</Button>
      </div>
      <Table columns={columns} dataSource={schedules} rowKey="id" loading={loading} size="middle" />

      <Modal title={editing ? '编辑课表' : '新增课表'} open={modalOpen}
             onCancel={() => setModalOpen(false)} onOk={() => form.submit()} width={560}>
        <Form form={form} layout="vertical" onFinish={handleSave}>
          <Form.Item name="courseId" label="课程" rules={[{ required: true }]}>
            <Select options={courses} showSearch optionFilterProp="label" />
          </Form.Item>
          <Form.Item name="teacherId" label="教师" rules={[{ required: true }]}>
            <Select options={teachers} />
          </Form.Item>
          <Form.Item name="dayOfWeek" label="星期" rules={[{ required: true }]}>
            <Select options={[1,2,3,4,5,6,7].map(d => ({ value: d, label: dayNames[d] }))} />
          </Form.Item>
          <Space>
            <Form.Item name="startTime" label="开始时间" rules={[{ required: true }]}><Input placeholder="08:30" /></Form.Item>
            <Form.Item name="endTime" label="结束时间" rules={[{ required: true }]}><Input placeholder="10:05" /></Form.Item>
          </Space>
          <Form.Item name="location" label="上课地点"><Input /></Form.Item>
          <Space>
            <Form.Item name="weekStart" label="起始周"><InputNumber min={1} max={18} /></Form.Item>
            <Form.Item name="weekEnd" label="结束周"><InputNumber min={1} max={18} /></Form.Item>
          </Space>
          <Form.Item name="scheduleType" label="排课类型">
            <Select options={[{ value: 0, label: '每周' }, { value: 1, label: '单周' }, { value: 2, label: '双周' }]} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
