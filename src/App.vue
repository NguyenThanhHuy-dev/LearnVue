<template>
  <h1>Hi</h1>
  <input type="number" placeholder="id" v-model="idToDelete">
  <input type="text" placeholder="title" v-model="title">
  <input type="text" placeholder="body" v-model="body">
  <button @click="createPost" :disabled="!checkTitle">Create Post</button>
  <p></p>
  <!-- <p>{{ text }}</p> -->
  <button @click="loadPosts">Get Posts</button>
  <li v-for="post in posts" :key="post.id">
    {{ post.id }} - {{ post.title }}</li>

  <button @click="deletePost()">Delete Post</button>

  <!-- <button @click="getWeatherInfo">Get Weather Info</button> -->

</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
// import axios from 'axios';
import { callGetPosts, callCreatePost, callDeletePost } from './services/api.js';
// import { RouterLink } from 'vue-router';

const idToDelete = ref(1);
const title = ref('');
const body = ref('');

const posts = ref([]);



// const getPosts = () => {
//   axios.get('http://127.0.0.1:5000/posts')
//     .then(response => {
//       console.log("Response: ", response.data);
//       posts.value = response.data.posts;
//       console.log("Posts: ", posts.value);

//     }).catch(error => {
//       console.error("Error fetching data:", error);
//     });

// }
const loadPosts = async () => {
  const data = await callGetPosts();
  posts.value = data.posts;
  console.log("Posts loaded: ", posts.value);
}


// const createPost = () => {
//   axios.post('http://127.0.0.1:5000/posts', {
//     id: createId.value,
//     title: title.value,
//     body: body.value
//   }).then(response => {
//     console.log("Post created: ", response.data);
//     loadPosts();
//   }).catch(error => {
//     console.error("Error creating post:", error);
//   });
// }

const createPost = async () => {
  await callCreatePost(createId.value, title.value, body.value);
  await loadPosts();

}

const createId = computed(() => {
  return posts.value.length + 1;
})

// const deletePost = (postId) => {
//   axios.delete(`http://127.0.0.1:5000/posts/${postId}`)
//     .then(response => {
//       console.log("Post deleted: ", response.data);
//       loadPosts();
//     }).catch(error => {
//       console.error("Error deleting post:", error);
//     });
// }

const deletePost = async () => {
  await callDeletePost(idToDelete.value);
  await loadPosts();
}

// use watch
watch(posts, (newPosts) => {
  console.log("Posts updated from watch:", newPosts);
});

watch(title, newTitle => {
  console.log("Title changed to:", newTitle);
})

const checkTitle = computed(() => {
  return title.value.trim() !== '';
})

onMounted(() => {
  loadPosts();
});


// const getWeatherInfo = () => {
//   axios.get('https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=c2b593a744be58098817f85239e6667e')
//     .then(response => {
//       console.log("Weather Response: ", response.data);
//     }).catch(error => {
//       console.error("Error fetching weather data:", error);
//     });
// }



</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
</style>
