package com.cloudnote.service.impl;

import cn.hutool.crypto.digest.BCrypt;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.cloudnote.dto.LoginDTO;
import com.cloudnote.dto.RegisterDTO;
import com.cloudnote.entity.User;
import com.cloudnote.mapper.UserMapper;
import com.cloudnote.service.UserService;
import com.cloudnote.util.JwtUtil;
import com.cloudnote.vo.LoginVO;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.BeanUtils;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

/**
 * 用户服务实现
 */
@Slf4j
@Service
public class UserServiceImpl implements UserService {

    @Resource
    private UserMapper userMapper;

    @Resource
    private JwtUtil jwtUtil;

    @Override
    public void register(RegisterDTO registerDTO) {
        // 检查用户名是否存在
        LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(User::getUsername, registerDTO.getUsername());
        User existUser = userMapper.selectOne(wrapper);
        
        if (existUser != null) {
            throw new RuntimeException("用户名已存在");
        }

        // 创建用户
        User user = new User();
        BeanUtils.copyProperties(registerDTO, user);
        String hashedPassword = BCrypt.hashpw(registerDTO.getPassword());
        user.setPassword(hashedPassword);
        
        userMapper.insert(user);
    }

    @Override
    public LoginVO login(LoginDTO loginDTO) {
        // 查询用户
        LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
        wrapper.eq(User::getUsername, loginDTO.getUsername());
        User user = userMapper.selectOne(wrapper);
        
        if (user == null) {
            throw new RuntimeException("用户名或密码错误");
        }

        // 验证密码
        boolean passwordMatch = BCrypt.checkpw(loginDTO.getPassword(), user.getPassword());
        if (!passwordMatch) {
            throw new RuntimeException("用户名或密码错误");
        }

        // 生成Token
        String token = jwtUtil.generateToken(user.getUserId(), user.getUsername());

        // 构建返回结果
        LoginVO loginVO = new LoginVO();
        loginVO.setToken(token);
        loginVO.setUserId(user.getUserId());
        loginVO.setUsername(user.getUsername());
        loginVO.setEmail(user.getEmail());
        loginVO.setAvatar(user.getAvatar());

        return loginVO;
    }

    @Override
    public com.cloudnote.vo.UserInfoVO getUserInfo(Integer userId) {
        User user = userMapper.selectById(userId);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }

        com.cloudnote.vo.UserInfoVO userInfoVO = new com.cloudnote.vo.UserInfoVO();
        BeanUtils.copyProperties(user, userInfoVO);
        return userInfoVO;
    }

    @Override
    public void updateUserInfo(Integer userId, com.cloudnote.dto.UpdateUserInfoDTO updateUserInfoDTO) {
        User user = userMapper.selectById(userId);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }

        // 如果要修改用户名，检查用户名是否已存在
        if (updateUserInfoDTO.getUsername() != null && 
            !updateUserInfoDTO.getUsername().equals(user.getUsername())) {
            LambdaQueryWrapper<User> wrapper = new LambdaQueryWrapper<>();
            wrapper.eq(User::getUsername, updateUserInfoDTO.getUsername());
            User existUser = userMapper.selectOne(wrapper);
            if (existUser != null) {
                throw new RuntimeException("用户名已存在");
            }
            user.setUsername(updateUserInfoDTO.getUsername());
        }

        // 更新昵称
        if (updateUserInfoDTO.getNickname() != null) {
            user.setNickname(updateUserInfoDTO.getNickname());
        }

        // 更新邮箱
        if (updateUserInfoDTO.getEmail() != null) {
            user.setEmail(updateUserInfoDTO.getEmail());
        }

        // 更新头像
        if (updateUserInfoDTO.getAvatar() != null) {
            user.setAvatar(updateUserInfoDTO.getAvatar());
        }

        userMapper.updateById(user);
        log.info("用户信息更新成功 - 用户ID: {}", userId);
    }

    @Override
    public void updatePassword(Integer userId, com.cloudnote.dto.UpdatePasswordDTO updatePasswordDTO) {
        // 验证新密码和确认密码是否一致
        if (!updatePasswordDTO.getNewPassword().equals(updatePasswordDTO.getConfirmPassword())) {
            throw new RuntimeException("两次输入的密码不一致");
        }

        User user = userMapper.selectById(userId);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }

        // 验证旧密码
        boolean passwordMatch = BCrypt.checkpw(updatePasswordDTO.getOldPassword(), user.getPassword());
        if (!passwordMatch) {
            throw new RuntimeException("旧密码错误");
        }

        // 更新密码
        String hashedPassword = BCrypt.hashpw(updatePasswordDTO.getNewPassword());
        user.setPassword(hashedPassword);
        userMapper.updateById(user);
        
        log.info("密码修改成功 - 用户ID: {}", userId);
    }
}
