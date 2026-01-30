import axios from 'axios'

export const callGetPosts = async() => {
    const response = await axios.get('http://127.0.0.1:5000/posts');
    return response.data;

}   

export const callCreatePost = async(id,title, body) => {
        const response = await axios.post('http://127.0.0.1:5000/posts', {
        id: id,
        title: title,
        body: body
    });
    return response.data;
}

export const callDeletePost = async(postId) => {
    const response = await axios.delete('http://127.0.0.1:5000/posts' + `/${postId}`);
    return response.data;
}