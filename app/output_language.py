from __future__ import annotations

from app import globals


_LANGUAGE_LABELS = {
    "zh": "Simplified Chinese",
    "zh-cn": "Simplified Chinese",
    "zh_hans": "Simplified Chinese",
    "simplified chinese": "Simplified Chinese",
    "chinese": "Simplified Chinese",
    "cn": "Simplified Chinese",
    "en": "English",
    "en-us": "English",
    "english": "English",
}

_ZH_CN_MESSAGES = {
    "banner.agent_name.default": "SweEnvSetupAgent",
    "banner.agent_name.context_retrieval": "上下文检索代理",
    "banner.agent_name.patch_generation": "补丁生成",
    "banner.agent_name.fix_location_generation": "修复点生成",
    "issue.description": "问题描述",
    "ui.context_retrieval_banner": "任务 {task_id} 第 {iteration_num} 轮 上下文检索 第 {round_num} 轮",
    "ui.context_retrieval_panel_desc": "上下文检索 {round_num}",
    "ui.context_retrieval_short": "上下文检索",
    "ui.agent_selected_api_calls": "代理选择的 API 调用",
    "ui.dockerfile_generation_banner": "第 {iteration_num} 轮：Dockerfile 生成",
    "ui.eval_script_generation_banner": "任务 {task_id} 第 {iteration_num} 轮：Eval Script 生成",
    "ui.test_analysis_banner": "任务 {task_id} 第 {iteration_num} 轮：构建 Docker 并运行测试",
    "ui.test_analysis_panel_desc": "测试分析",
    "ui.test_analysis_round_desc": "测试分析轮次",
    "ui.try_desc": "第 {current} / {total} 次",
    "ui.retry_desc": "重试 {current}/{total}",
    "ui.dockerfile_generation_try_desc": "Dockerfile 生成 第 {current}/{total} 次",
    "ui.eval_script_generation_try_desc": "Eval Script 生成 第 {current}/{total} 次",
    "runtime.total_tasks": "任务总数：{count}",
    "runtime.total_processes": "进程总数：{count}",
    "runtime.task_group_info": "任务分组信息：（分组数：{count}）",
    "runtime.task_group_item": "\t{key}: {count} 个任务",
    "runtime.single_process": "以单进程模式运行。",
    "runtime.finished_all_tasks": "已顺序完成全部任务。",
    "runtime.only_save_sbfl": "仅保存 SBFL 结果，正在退出。",
    "runtime.post_process": "开始对已完成实验结果做后处理。",
    "runtime.swe_input_created": "已生成 SWE-Bench 输入文件：{path}",
    "runtime.sorted_task_groups": "已排序任务分组：{groups}",
    "runtime.task_group_finished": "任务组 {gid} 已成功完成。",
    "runtime.task_group_failed": "任务组 {gid} 失败：{error}",
    "runtime.all_task_groups_processed": "全部任务组已处理完毕。",
    "runtime.start_task_group": "开始处理任务组 {gid}。任务数：{count}。",
    "runtime.timeout_kill": "[超时] 任务 {task_id} 超过 {timeout_seconds}s，正在终止...",
    "runtime.status_exists_skip": "任务 {task_id} 已存在状态文件，跳过执行",
    "runtime.cleared_stale_dir": "已清理旧任务目录 {path}，因为其中没有 status.json",
    "runtime.clear_dir_error": "清理任务目录 {path} 时出错：{error}",
    "runtime.running_task": "============= 正在运行任务 {task_id} =============",
    "runtime.task_success": "任务 {task_id} 已成功完成。",
    "runtime.task_failed_no_exception": "任务 {task_id} 失败，但未抛出异常。",
    "runtime.task_failed_exception": "任务 {task_id} 因异常失败：{error}。",
    "runtime.task_missing_commit": "任务 {task_id} 缺少 commit 信息，跳过补丁生成",
    "runtime.no_patch_generate": "任务 {task_id}：无需生成补丁（commit 为空或相同）",
    "runtime.generating_patch": "任务 {task_id}：正在从 {base} 生成补丁到 {target}",
    "runtime.patch_not_found": "任务 {task_id}：无需生成补丁（未找到 commit）",
    "runtime.patch_generated": "任务 {task_id}：补丁已生成（{size} 字节）",
    "runtime.metadata_invalid": "任务 {task_id}：元数据文件不存在或无效！",
    "runtime.empty_gold_patch": "任务 {task_id}：gold patch 为空！",
    "progress.tasks": ">>> 已完成 {completed}/{total_num_tasks} 个任务。任务组进度：{completed_groups}/{total_num_task_groups}。",
    "progress.task_groups": ">>>>>> 已完成 {completed}/{total_num_task_groups} 个任务组。",
    "raw_task.cloned_repo": "已将源码克隆到 {path}。",
    "raw_task.remove_existing_path": "路径 {path} 已存在。为获取全新仓库副本，将先删除它。",
    "task.removed_repo": "已删除项目仓库：{path}",
    "utils.error_running_command": "执行命令出错：{cmd}, {error}",
    "utils.running_command": "正在执行命令：{cmd}",
    "utils.diff_error": "生成 {base_commit} 与 {target_commit} 之间的 diff 时出错：{error}",
    "utils.diff_unexpected_error": "git_diff_commits 出现未预期错误：{error}",
    "model.context_length_exceeded": "上下文长度超限",
    "agent.unknown_tool": "调用了不存在的工具。",
    "agent.tool_exception": "工具执行时抛出了异常。",
    "context.tool_nothing": "工具未返回结果，可能是主代理提供的线索不足。",
    "context.tool_json": "工具返回了另一代理生成的 JSON 格式检索 API 选择结果。",
    "context.collected_info": "来自上下文检索代理的已收集信息：\n{content}\n\n",
    "context.collect_success": "上下文信息收集成功。",
    "context.collect_failure": "上下文信息收集失败。",
    "test_analysis.docker_disabled": "Docker 已禁用或不可用。仅生成了 Dockerfile/eval.sh。\n{tool_output}\n\n",
    "test_analysis.docker_disabled_short": "Docker 已禁用，跳过构建和运行。",
    "test_analysis.build_error_for_llm": "测试未能成功运行，因为在构建 dockerfile 时遇到以下错误：\n{tool_output}\n\n",
    "test_analysis.build_failure": "构建镜像失败！",
    "test_analysis.build_success": "镜像构建成功！",
    "test_analysis.build_success_test_failed": "镜像构建成功，但测试校验失败！",
    "test_analysis.analyzing": "开始分析测试日志",
    "test_analysis.is_finish_incorrect": "代理返回的 is_finish 不正确。",
    "test_analysis.analysis_json": "工具返回了另一代理生成的 JSON 结果。",
    "test_analysis.image_built": "镜像构建成功！\n",
    "test_analysis.image_building": "正在构建镜像 {task_id}\n使用的 dockerfile 如下：\n{dockerfile}\n",
    "test_analysis.docker_image_built": "Docker 镜像 {image_name} 构建成功。\n",
    "test_analysis.failed_build_docker": "Docker 镜像构建失败。",
    "test_analysis.unexpected_build_error": "构建镜像时发生未预期错误。",
    "test_analysis.check_exit_code": "已构建 Docker 镜像、运行 eval script，并检查退出码\n{message}",
    "test_analysis.container_pushed": "容器已推送到 {remote_tag}。\n",
    "test_analysis.container_pushed_summary": "容器已推送到远端。\n",
    "test_analysis.push_failed_warning": "警告：容器推送到远端失败：{error}\n",
    "test_analysis.exit_code_pair": "应用/未应用 gold patch 的退出码：{testonly_code}/{testwithfix_code}",
    "test_analysis.exit_code_missing_testonly": "TestOnly 失败：无法从输出中提取 OPENSWE_EXIT_CODE",
    "test_analysis.exit_code_missing_testwithfix": "TestWithFix 失败：无法从输出中提取 OPENSWE_EXIT_CODE",
    "test_analysis.exit_code_passed": "退出码校验通过！",
    "test_analysis.testonly_should_fail": "TestOnly 预期失败但实际通过",
    "test_analysis.testwithfix_should_pass": "TestWithFix 预期通过但实际失败",
    "test_analysis.dual_validation_failed": "SWEBench 双阶段校验失败：{reasons}",
    "test_analysis.container_started_tool": "容器 {container_id} 已启动。\n",
    "test_analysis.container_started_summary": "容器已启动。\n",
    "test_analysis.eval_script_written": "任务 {instance_id} 的 eval script 已写入 {path}，现在复制到容器...",
    "test_analysis.test_output_written": "任务 {instance_id}（{testname}）的测试输出已写入 {path}",
    "test_analysis.container_started_log": "任务 {instance_id} 的容器已启动：{container_id}",
    "test_analysis.build_error_log": "错误：{error_msg}",
    "test_analysis.unexpected_build_error_log": "未预期错误：{error}",
    "test_analysis.push_failed_log": "推送容器失败：{error}",
    "test_analysis.evaluation_error": "评测异常 {instance_id}: {error}\n{traceback}\n请查看 {log_path} 获取更多信息。",
    "test_analysis.evaluation_error_summary": "评测过程中发生错误。\n",
    "test_analysis.unexpected_eval_error": "评测任务 {instance_id} 时出错：{error}\n{traceback}\n请查看 {log_path} 获取更多信息。",
    "test_analysis.unexpected_eval_error_summary": "发生未预期错误。\n",
    "test_analysis.no_test_output": "未生成 test_output.txt。请检查 dockerfile 和 eval script 是否正确。\n",
    "test_analysis.no_test_results_summary": "未能获取测试结果。",
    "test_analysis.found_test_output": "已找到 test_output.txt，等待分析。",
    "test_analysis.got_test_results_summary": "测试结果获取成功。",
    "docker_utils.remove_image_attempt": "正在尝试删除镜像 {image_id}...",
    "docker_utils.remove_image_done": "镜像 {image_id} 已删除。",
    "docker_utils.remove_image_failed": "删除镜像 {image_id} 失败：{error}\n{traceback}",
    "docker_utils.stop_container_attempt": "正在尝试停止容器 {name}...",
    "docker_utils.stop_container_failed": "停止容器 {name} 失败：{error}。正在尝试强制杀掉...",
    "docker_utils.force_kill_container": "正在强制杀掉容器 {name}，PID 为 {pid}...",
    "docker_utils.container_pid_invalid": "容器 {name} 的 PID 为 {pid}，不执行强制杀掉。",
    "docker_utils.force_kill_failed": "强制杀掉容器 {name} 失败：{error}\n{traceback}",
    "docker_utils.remove_container_attempt": "正在尝试删除容器 {name}...",
    "docker_utils.remove_container_done": "容器 {name} 已删除。",
    "docker_utils.remove_container_failed": "删除容器 {name} 失败：{error}\n{traceback}",
    "docker_utils.command_timeout": "命令 '{cmd}' 在 {timeout} 秒后超时",
    "docker_utils.base_image_not_found": "未找到基础镜像 {image_name}。",
    "docker_utils.cleaning_cached_images": "正在清理缓存镜像...",
    "docker_utils.error_removing_image": "删除镜像 {image_name} 时出错：{error}",
    "docker_utils.removed_images": "已删除 {removed} 个镜像。",
    "docker_utils.check_image_exists": "正在检查镜像 {test_image_name} 是否已存在于本地...",
    "docker_utils.image_found": "已在本地找到镜像 {test_image_name}。",
    "docker_utils.creating_container": "正在为 {instance_id} 创建容器...",
    "docker_utils.image_not_found_local": "本地未找到 {instance_id} 对应的镜像 {test_image_name}。",
    "docker_utils.create_container_error": "为 {instance_id} 创建容器时出错：{error}",
    "docker_utils.tagging_image": "正在将镜像 '{image_tag}' 标记为 '{remote_tag}'",
    "docker_utils.pushing_image": "正在将镜像 '{remote_tag}' 推送到镜像仓库...",
    "docker_utils.push_success": "镜像 '{remote_tag}' 推送成功",
    "docker_utils.push_unexpected_error": "推送镜像时发生未预期错误：{error}",
}


def get_output_language() -> str:
    language = getattr(globals, "output_language", "zh-CN") or "zh-CN"
    return str(language).strip() or "zh-CN"


def describe_output_language(language: str | None = None) -> str:
    value = (language or get_output_language()).strip()
    return _LANGUAGE_LABELS.get(value.lower(), value)


def is_chinese_output(language: str | None = None) -> bool:
    value = (language or get_output_language()).strip().lower()
    return value.startswith("zh") or value in {"cn", "chinese", "simplified chinese"}


def tr(message_key: str, default: str | None = None, **kwargs) -> str:
    template = default
    if is_chinese_output():
        template = _ZH_CN_MESSAGES.get(message_key, default or message_key)
    elif template is None:
        template = message_key
    return template.format(**kwargs)


def get_output_language_instruction(
    *,
    for_json: bool = False,
    for_code: bool = False,
) -> str:
    language_label = describe_output_language()
    lines = [
        "Output language requirement:",
        f"- All human-readable explanations, summaries, reports, and guidance must be written in {language_label}.",
        "- Do not translate code, shell commands, file paths, package names, API names, XML tags, or other identifiers.",
    ]
    if for_json:
        lines.append(
            "- Keep all required JSON keys exactly as specified. Only JSON string values should follow the output language requirement."
        )
    if for_code:
        lines.append(
            "- Generated source code or shell script syntax must remain valid. Only optional comments or prose outside code may use the configured output language."
        )
    return "\n".join(lines)
