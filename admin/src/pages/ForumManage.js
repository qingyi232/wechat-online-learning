import React, { useEffect, useState } from 'react';
import { Table, Button, Tag, Space, Modal, message, Typography } from 'antd';
import api from '../utils/api';

const typeMap = { 1: '技术交流', 2: '考研分享', 3: '学习心得' };

export default function ForumManage() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { loadPosts(); }, []);

  const loadPosts = async () => {
    setLoading(true);
    const data = await api.get('/api/forum/posts', { params: { page: 0, size: 100 } });
    setPosts(data?.content || []);
    setLoading(false);
  };

  const deletePost = (id) => {
    Modal.confirm({
      title: '删除帖子', content: '确认删除该帖子及所有回复？',
      onOk: async () => {
        await api.delete(`/api/forum/post/${id}`);
        message.success('删除成功');
        loadPosts();
      }
    });
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '标题', dataIndex: 'title', ellipsis: true },
    { title: '作者', dataIndex: 'userNickname', width: 100 },
    { title: '分类', dataIndex: 'type', width: 100,
      render: v => <Tag color="processing">{typeMap[v] || '其他'}</Tag> },
    { title: '浏览量', dataIndex: 'viewCount', width: 80 },
    { title: '发布时间', dataIndex: 'createTime', width: 170 },
    { title: '操作', width: 100, render: (_, r) => (
      <Button size="small" danger onClick={() => deletePost(r.id)}>删除</Button>
    )},
  ];

  return (
    <div>
      <Typography.Title level={4}>论坛管理</Typography.Title>
      <Table columns={columns} dataSource={posts} rowKey="id" loading={loading} size="middle" />
    </div>
  );
}
